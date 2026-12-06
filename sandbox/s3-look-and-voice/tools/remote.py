#!/usr/bin/env python3
"""Ask a hosted model for the same materials, through OpenRouter.

    uv run sandbox/s3-look-and-voice/tools/remote.py --dry --only stone
    uv run sandbox/s3-look-and-voice/tools/remote.py --only stone,plaster
    uv run sandbox/s3-look-and-voice/tools/remote.py --only stone --model google/gemini-3-pro-image
    uv run sandbox/s3-look-and-voice/tools/remote.py --edit staging/stone-1101.png \
        --instruction "the same wall, mortar darker, no patches of bare stone"

Same prompts as `forge.py`, same staging folder, same crush afterwards. The point
is not that a hosted model is better in the abstract: it is that it can be *told
what to change* in words, which nothing running locally can do yet.

The key is never printed. It comes from OPENROUTER_API_KEY, or from the
`openrouter` entry in `~/.pi/agent/auth.json`, which is read here and used here.
Cost is reported per image from the response's `usage.cost`, so a test run says
what it actually spent.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = []
# ///
import argparse
import base64
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MATERIALS = ROOT / "materials.json"
STAGING = ROOT / "staging"
ENDPOINT = "https://openrouter.ai/api/v1/images"
AUTH = pathlib.Path.home() / ".pi/agent/auth.json"
RIG_ENV = pathlib.Path.home() / ".config/rig/openrouter.env"

DEFAULT_MODEL = "google/gemini-nano-banana-2.1"

# What the same prompt costs on each, at 2K, from OpenRouter's own price list on
# 2026-12-06. Quoted so a test run is a decision rather than a surprise.
PRICES = {
    "google/gemini-nano-banana-2.1": 0.0504,
    "google/gemini-3.1-flash-image": 0.101,
    "google/gemini-3.1-flash-lite-image": 0.0336,
    "google/gemini-3-pro-image": 0.134,
    "openai/gpt-5-image": 0.04,
    "openai/gpt-5.4-image-2": 0.03,
}


def key() -> str:
    """From the env, then ~/.config/rig/openrouter.env, then pi's auth store.

    The value is never printed. `~/.config/rig/openrouter.env` is mode 600 and
    lives outside every repo, which is where a credential belongs.
    """
    value = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if value:
        return value
    for path, reader in ((RIG_ENV, _from_env_file), (AUTH, _from_auth)):
        if path.exists():
            value = reader(path)
            if value:
                return value
    raise SystemExit(f"no OpenRouter key: set OPENROUTER_API_KEY or write {RIG_ENV}")


def _from_env_file(path: Path) -> str:
    for line in path.read_text().splitlines():
        if line.startswith("OPENROUTER_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def _from_auth(path: Path) -> str:
    return ((json.loads(path.read_text()).get("openrouter") or {}).get("key") or "").strip()


def post(body: dict, timeout: float = 240) -> dict:
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {key()}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/rig",
            "X-Title": "Rig material test",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as error:
        detail = error.read().decode()[:600]
        raise SystemExit(f"OpenRouter said {error.code}: {detail}")


def data_url(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()


def ask(body: dict, dry: bool) -> None:
    if dry:
        print(json.dumps({**body, "prompt": body["prompt"][:70] + "…"}, indent=2)[:1200])
        return
    answer = post(body)
    images = answer.get("data") or []
    if not images:
        raise SystemExit(f"no image came back: {json.dumps(answer)[:400]}")
    cost = (answer.get("usage") or {}).get("cost")
    for index, image in enumerate(images):
        blob = image.get("b64_json")
        if not blob:
            raise SystemExit(f"image {index} had no b64_json: {list(image)}")
        suffix = "" if index == 0 else f"-{index}"
        target = STAGING / f"{body['_name']}{suffix}.png"
        target.write_bytes(base64.b64decode(blob))
        spent = f"  ${cost:.4f}" if cost is not None else ""
        print(f"{target.name:34s} {target.stat().st_size / 1024:6.0f} KB{spent}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--only", default=None, help="comma-separated material names")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--resolution", default="2K", choices=["1K", "2K", "4K"])
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--edit", type=Path, default=None, help="an image to change instead of a fresh prompt")
    parser.add_argument("--instruction", default=None, help="what to change, with --edit")
    parser.add_argument("--out", default=None, help="name for an --edit result")
    parser.add_argument("--dry", action="store_true", help="print the request and spend nothing")
    args = parser.parse_args()

    STAGING.mkdir(parents=True, exist_ok=True)

    if args.edit:
        if not args.instruction:
            raise SystemExit("--edit needs --instruction")
        name = args.out or f"{args.edit.stem}-edit"
        body = {
            "_name": name,
            "model": args.model,
            "prompt": args.instruction,
            "resolution": args.resolution,
            "aspect_ratio": "1:1",
            "input_references": [{"type": "image_url", "image_url": {"url": data_url(args.edit)}}],
        }
        ask(body, args.dry)
        return

    spec = json.loads(MATERIALS.read_text())
    wanted = set(args.only.split(",")) if args.only else None
    chosen = [m for m in spec["materials"] if wanted is None or m["name"] in wanted]
    if not chosen:
        raise SystemExit(f"no such material: {args.only}")

    price = PRICES.get(args.model)
    if price is not None:
        print(f"{args.model}: about ${price:.4f} per image at 2K, "
              f"${price * len(chosen):.2f} for {len(chosen)}")
    else:
        print(f"{args.model}: price unknown to this script — check before a big run")

    for material in chosen:
        seed = args.seed if args.seed is not None else material["seed"]
        body = {
            "_name": f"{material['name']}-{seed}",
            "model": args.model,
            "prompt": material["prompt"],
            "resolution": args.resolution,
            "aspect_ratio": "1:1",
            "seed": seed,
            "n": 1,
        }
        ask(body, args.dry)

    if not args.dry:
        print(f"\nnext: uv run {ROOT}/tools/crush.py {STAGING} --out room/textures/remote --sheet")


if __name__ == "__main__":
    main()
