#!/usr/bin/env python3
"""Ask the ComfyUI on the mini for the alcove's materials.

    uv run sandbox/s3-look-and-voice/tools/forge.py --only stone
    uv run sandbox/s3-look-and-voice/tools/forge.py --only stone,planks --steps 20
    uv run sandbox/s3-look-and-voice/tools/forge.py --list

Reads the prompts in `materials.json`, fills the graph in `material-workflow.json`,
posts it to a local ComfyUI and writes the 1024 px results into `staging/` — which
is gitignored on purpose. The crushed 64 px tile is what gets committed; see
`crush.py` and `docs/ART-METHODS.md`.

Reach a ComfyUI on the mini through a tunnel rather than exposing it:

    ssh -N -L 8188:127.0.0.1:8188 mini@mini

No dependencies: standard library only, so it runs on either machine.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = []
# ///
import argparse
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MATERIALS = ROOT / "materials.json"
WORKFLOW = ROOT / "tools/material-workflow.json"
STAGING = ROOT / "staging"
SERVER = "http://127.0.0.1:8188"

COLOURMAP = "colormap"  # the LoRA's token for an albedo, as opposed to a normal or roughness map


def get(server: str, path: str, timeout: float = 30) -> bytes:
    with urllib.request.urlopen(f"{server}{path}", timeout=timeout) as response:
        return response.read()


def post(server: str, path: str, payload: dict) -> dict:
    body = json.dumps(payload).encode()
    request = urllib.request.Request(
        f"{server}{path}", data=body, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read())


def graph(template: dict, prompt: str, seed: int, prefix: str, steps: int,
          sampler: str | None = None, scheduler: str | None = None,
          size: int = 1024, tiling: bool = True, cfg: float | None = None) -> dict:
    """Fill the placeholders. The positive prompt is the one node that says PROMPT."""
    out = json.loads(json.dumps(template))
    for node in out.values():
        kind, inputs = node.get("class_type"), node.get("inputs", {})
        if kind == "CLIPTextEncode" and inputs.get("text") == "PROMPT":
            inputs["text"] = prompt
        elif kind == "KSampler":
            inputs["seed"] = seed
            inputs["steps"] = steps
            if sampler:
                inputs["sampler_name"] = sampler
            if scheduler:
                inputs["scheduler"] = scheduler
            if cfg is not None:
                inputs["cfg"] = cfg
        elif kind in ("EmptyLatentImage", "EmptyFlux2LatentImage"):
            inputs["width"] = size
            inputs["height"] = size
        elif kind == "Flux2Scheduler":
            inputs["steps"] = steps
            inputs["width"] = size
            inputs["height"] = size
        elif kind == "SeamlessTile" and not tiling:
            inputs["tiling"] = "disable"
        elif kind == "SaveImage":
            inputs["filename_prefix"] = prefix
    return out


def run(server: str, prompt: str, seed: int, prefix: str, steps: int,
        timeout: float, name: str, sampler: str | None = None,
        scheduler: str | None = None, workflow: Path | None = None,
        size: int = 1024, tiling: bool = True, cfg: float | None = None) -> list[Path]:
    template = json.loads((workflow or WORKFLOW).read_text())
    queued = post(server, "/prompt", {"prompt": graph(
        template, prompt, seed, prefix, steps, sampler, scheduler, size, tiling, cfg)})
    if "prompt_id" not in queued:
        raise SystemExit(f"ComfyUI refused the graph: {json.dumps(queued)[:400]}")
    prompt_id = queued["prompt_id"]

    started = time.monotonic()
    while True:
        history = json.loads(get(server, f"/history/{prompt_id}"))
        if prompt_id in history:
            break
        if time.monotonic() - started > timeout:
            raise SystemExit(f"gave up after {timeout:.0f}s — check the server log")
        time.sleep(2.0)

    entry = history[prompt_id]
    status = entry.get("status", {})
    if status.get("status_str") == "error":
        raise SystemExit(f"the graph failed: {json.dumps(status)[:600]}")

    STAGING.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for index, image in enumerate(entry["outputs"]["10"]["images"]):
        query = urllib.parse.urlencode(
            {"filename": image["filename"], "subfolder": image["subfolder"], "type": image["type"]}
        )
        # Named by material and seed rather than by ComfyUI's counter, so the
        # path itself records what made the tile.
        suffix = "" if index == 0 else f"-{index}"
        target = STAGING / f"{name}-{seed}{suffix}.png"
        target.write_bytes(get(server, f"/view?{query}", timeout=120))
        written.append(target)
    return written


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--server", default=SERVER)
    parser.add_argument("--only", default=None, help="comma-separated material names")
    parser.add_argument("--steps", type=int, default=None, help="override the workflow's steps")
    parser.add_argument("--sampler", default=None, help="e.g. dpmpp_2m, euler_ancestral")
    parser.add_argument("--scheduler", default=None, help="e.g. karras, normal")
    parser.add_argument("--workflow", type=Path, default=None,
                        help="graph to use; defaults to tools/material-workflow.json")
    parser.add_argument("--size", type=int, default=1024)
    parser.add_argument("--cfg", type=float, default=None, help="override the workflow's cfg")
    parser.add_argument("--no-tiling", action="store_true", help="skip the seamless wrap")
    parser.add_argument("--seed", type=int, default=None, help="override every material's seed")
    parser.add_argument("--timeout", type=float, default=900.0)
    parser.add_argument("--list", action="store_true", help="print the materials and stop")
    parser.add_argument("--materials", type=Path, default=None, help="a different materials file")
    args = parser.parse_args()

    spec = json.loads((args.materials or MATERIALS).read_text())
    steps = args.steps or spec["base"]["steps"]
    wanted = set(args.only.split(",")) if args.only else None
    chosen = [m for m in spec["materials"] if wanted is None or m["name"] in wanted]
    if not chosen:
        raise SystemExit(f"no such material: {args.only}")

    if args.list:
        for m in chosen:
            print(f"{m['name']:10s} seed {m['seed']}  {m['used_for']}")
        return

    try:
        get(args.server, "/system_stats", timeout=10)
    except (urllib.error.URLError, OSError) as error:
        raise SystemExit(f"no ComfyUI at {args.server} ({error}) — is the tunnel up?")

    for m in chosen:
        prompt = f"{COLOURMAP}, {m['prompt']}"
        seed = args.seed if args.seed is not None else m["seed"]
        started = time.monotonic()
        files = run(args.server, prompt, seed, f"{m['name']}-{seed}", steps, args.timeout,
                    m["name"], args.sampler, args.scheduler, args.workflow,
                    args.size, not args.no_tiling, args.cfg)
        took = time.monotonic() - started
        for path in files:
            print(f"{m['name']:10s} seed {seed}  {took:5.1f}s  {path}  "
                  f"({path.stat().st_size / 1024:.0f} KB)")

    print(f"\nnext: uv run {ROOT}/tools/crush.py {STAGING} --out room/textures/forged --sheet")


if __name__ == "__main__":
    main()
