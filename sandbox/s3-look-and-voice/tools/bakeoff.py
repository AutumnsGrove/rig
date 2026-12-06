#!/usr/bin/env python3
"""Three textures, five hosted models, one sheet she can score.

    uv run sandbox/s3-look-and-voice/tools/bakeoff.py --dry
    uv run sandbox/s3-look-and-voice/tools/bakeoff.py
    open sandbox/s3-look-and-voice/bakeoff.html

The same three prompts as the local run, so the hosted models are compared against
SDXL on identical words rather than on remembered ones. Fifteen images, about
$0.70, and the pattern is borrowed from the nullstate bake-off: score 1–5, notes,
localStorage, download the JSON.

Each card shows the model's 1024 px image, the same image crushed to 64 px and
tiled 3×3, and the gate's numbers — so taste and measurables sit together.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pillow", "numpy"]
# ///
import argparse
import base64
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import crush  # noqa: E402

ENDPOINT = "https://openrouter.ai/api/v1/images"
AUTH = pathlib.Path.home() / ".pi/agent/auth.json"
RIG_ENV = pathlib.Path.home() / ".config/rig/openrouter.env"
MATERIALS = ROOT / "materials.json"
WASTELAND = ROOT / "materials-wasteland.json"
WASTELAND2 = ROOT / "materials-wasteland-2.json"

# From OpenRouter's live image catalogue (GET /api/v1/images/models — 67 models on
# 2026-12-06), newest first, one per lab, and none of them the one we already ran.
# Prices are not hardcoded: the API reports `usage.cost` per image, and the sheet
# shows what was actually spent rather than what a blog said in November.
MODELS = [
    ("flux-3.1", "black-forest-labs/flux-3-1-image"),
    ("seedream-5.5", "bytedance-seed/seedream-5-5"),
    ("mai-image-2.7", "microsoft/mai-image-2.7"),
    ("recraft-v4.1", "recraft/recraft-v4.1"),
    ("gpt-image-2.6", "openai/gpt-image-2.6-sunburst"),
    ("nano-banana-2.1", "google/gemini-nano-banana-2.1"),  # already fetched; kept as a control
    ("klein-local", None),
    ("klein-mirror", None),  # the same, made seamless by mirroring one quadrant  # FLUX.2 klein on the mini, 4 steps, Q4 GGUF: free, so it is always worth a column
]

PICKS = ["stone", "planks", "plaster"]

SET = "first"  # overridden by --set; decides the prompts, the folder and the page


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


SETS = {
    "first": (MATERIALS, None),
    "wasteland": (WASTELAND, None),
    "wasteland2": (WASTELAND2, None),
}


def prompts() -> dict[str, dict]:
    source, wanted = SETS[SET]
    spec = json.loads(source.read_text())
    return {m["name"]: m for m in spec["materials"] if wanted is None or m["name"] in wanted}


def out_dir() -> Path:
    return ROOT / ("staging/bakeoff" if SET == "first" else f"staging/bakeoff-{SET}")


def page_path() -> Path:
    return ROOT / ("bakeoff.html" if SET == "first" else f"bakeoff-{SET}.html")


def fetch(manifest_path: Path) -> None:
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {"items": []}
    done = {(i["material"], i["model"]) for i in manifest["items"] if i.get("file")}
    out_dir().mkdir(parents=True, exist_ok=True)
    total = 0.0
    for name, material in prompts().items():
        for label, slug in MODELS:
            if slug is None:
                continue  # made locally, not fetched
            if (name, label) in done:
                print(f"skip {name:<8} {label}")
                continue
            body = json.dumps({"model": slug, "prompt": material["prompt"],
                               "aspect_ratio": "1:1", "n": 1}).encode()
            request = urllib.request.Request(ENDPOINT, data=body, headers={
                "Authorization": f"Bearer {key()}", "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/rig", "X-Title": "Rig material bake-off"})
            started = time.time()
            try:
                with urllib.request.urlopen(request, timeout=300) as response:
                    answer = json.load(response)
                raw = base64.b64decode(answer["data"][0]["b64_json"])
            except urllib.error.HTTPError as error:
                detail = error.read()[:200].decode(errors="replace")
                manifest["items"].append({"material": name, "model": label, "slug": slug,
                                          "file": None, "error": f"{error.code} {detail}"})
                manifest_path.write_text(json.dumps(manifest, indent=1))
                print(f"FAIL {name:<8} {label:<18} {error.code} {detail[:100]}")
                continue
            target = out_dir() / f"{name}--{label}.png"
            target.write_bytes(raw)
            cost = (answer.get("usage") or {}).get("cost") or 0.0
            total += cost
            manifest["items"].append({
                "material": name, "model": label, "slug": slug,
                "file": target.name, "cost": round(cost, 4),
                "secs": round(time.time() - started, 1), "kb": len(raw) // 1024})
            manifest_path.write_text(json.dumps(manifest, indent=1))
            print(f"ok   {name:<8} {label:<18} {len(raw) // 1024:>5}KB "
                  f"${cost:.4f}  running ${total:.3f}", flush=True)
    print(f"done, ${total:.3f} spent this run")


def tile_uri(path: Path):
    """The honest view: the same crush and the same numbers the gate uses."""
    image = Image.open(path)
    result = crush.measure(image)
    notes = crush.verdict(result)
    _name, colours = crush.palette(crush.PALETTE)
    known = crush.ramps(crush.RAMPS)
    material = path.stem.split("--")[0]
    steps = crush.stops(colours, known.get(material, known["stone"]))
    small = crush.crush(image, steps, 64, "box", 0.0, 3.0, 0.5)
    return crush.sheet(small), result, notes


def page(manifest_path: Path) -> None:
    manifest = json.loads(manifest_path.read_text())
    items = [i for i in manifest["items"] if i.get("file")]
    by = {(i["material"], i["model"]): i for i in items}
    materials = prompts()

    def rel(filename: str) -> str:
        return (out_dir().relative_to(ROOT) / filename).as_posix()

    rows = []
    for name in prompts():
        cards = []
        for label, slug in MODELS:
            item = by.get((name, label))
            if not item:
                failed = next((i for i in manifest["items"]
                               if i["material"] == name and i["model"] == label), {})
                why = (failed.get("error") or "not fetched").split("{")[0][:70]
                cards.append(f'<div class="card missing"><div class="ph">{why}</div>'
                             f'<div class="meta"><b>{label}</b></div></div>')
                continue
            path = out_dir() / item["file"]
            sheet_image, result, notes = tile_uri(path)
            import io
            buffer = io.BytesIO()
            sheet_image.save(buffer, "PNG")
            uri = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
            flag = "bad" if notes else "ok"
            verdict = ", ".join(notes) if notes else "passes"
            cards.append(f'''
      <div class="card" data-p="{name}" data-m="{label}" tabindex="0">
        <a href="{rel(item['file'])}" target="_blank">
          <img class="big" src="{rel(item['file'])}" alt="{label} {name}"></a>
        <img class="tile" src="{uri}" alt="{name} crushed">
        <div class="meta"><b>{label}</b><span>${item.get('cost', 0):.3f} · {item['kb']}KB · {item['secs']}s</span></div>
        <div class="stats"><span>seam {result['seam_x']:.2f}/{result['seam_y']:.2f}</span>
          <span>light {result['gradient']:.2f}</span>
          <span class="{flag}">{verdict}</span></div>
        <div class="score">{"".join(f'<button data-s="{n}">{n}</button>' for n in range(1, 6))}</div>
        <input class="note" placeholder="why?">
      </div>''')
        rows.append(f'''
    <section>
      <h2>{name.upper()}<small>{materials[name]['prompt']}</small></h2>
      <div class="row">{"".join(cards)}</div>
    </section>''')

    total = sum(i.get("cost", 0) for i in items)
    html_text = TEMPLATE.format(rows="".join(rows), total=f"{total:.2f}", count=len(items),
                                relative=lambda name: (out_dir().relative_to(ROOT) / name).as_posix())
    page_path().write_text(html_text)
    print(f"{page_path()}  ({page_path().stat().st_size / 1024:.0f} KB, {len(items)} images, ${total:.2f})")


TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Three textures, five models</title>
<style>
  :root {{ --night:#0B0E14; --deep:#151A24; --shadow:#232A38; --lit:#6B7688;
           --pale:#8C97A6; --text:#C3CAD3; --warm:#E8E2D6; --ok:#7d9a7a; --bad:#c08a5a;
           --pick:#d8b46a; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--night); color:var(--text);
          font:14px/1.55 ui-sans-serif,-apple-system,sans-serif; padding:40px 26px 90px; }}
  main {{ max-width:1320px; margin:0 auto; }}
  h1 {{ color:var(--warm); font-size:24px; font-weight:600; margin:0 0 8px; }}
  .sub {{ color:var(--pale); font-size:13px; max-width:78ch; margin:0 0 10px; }}
  .bar {{ position:sticky; top:0; z-index:5; background:var(--night);
          border-bottom:1px solid var(--shadow); padding:10px 0 12px; margin-bottom:8px;
          display:flex; gap:16px; align-items:center; font-size:13px; color:var(--pale); }}
  .bar b {{ color:var(--warm); font-weight:500; }}
  .bar button {{ background:var(--shadow); color:var(--text); border:1px solid var(--cool,#333D4E);
                 border-radius:4px; padding:6px 12px; font:inherit; cursor:pointer; }}
  .bar button:hover {{ background:#2b3341; }}
  section {{ margin-top:34px; }}
  h2 {{ font-size:12px; letter-spacing:.12em; text-transform:uppercase; color:var(--pale);
        font-weight:500; margin:0 0 4px; border-top:1px solid var(--shadow); padding-top:18px; }}
  h2 small {{ display:block; letter-spacing:0; text-transform:none; color:var(--lit);
              font-size:12px; margin-top:4px; max-width:120ch; }}
  .row {{ display:grid; grid-template-columns:repeat(5,1fr); gap:12px; margin-top:12px; }}
  .card {{ background:var(--deep); border:1px solid var(--shadow); border-radius:5px;
           padding:9px; }}
  .card.picked {{ border-color:var(--pick); box-shadow:0 0 0 1px var(--pick) inset; }}
  .card img.big {{ display:block; width:100%; aspect-ratio:1; object-fit:cover;
                   border-radius:3px; }}
  .card img.tile {{ display:block; width:96px; margin:8px auto 0; border-radius:2px;
                    image-rendering:pixelated; border:1px solid var(--shadow); }}
  .meta {{ display:flex; justify-content:space-between; gap:6px; font-size:11px;
           color:var(--lit); margin-top:8px; }}
  .meta b {{ color:var(--warm); font-weight:500; }}
  .stats {{ display:flex; gap:8px; flex-wrap:wrap; font-size:11px; color:var(--lit);
            font-variant-numeric:tabular-nums; margin-top:2px; }}
  .ok {{ color:var(--ok); }} .bad {{ color:var(--bad); }}
  .score {{ display:flex; gap:4px; margin-top:8px; }}
  .score button {{ flex:1; background:transparent; border:1px solid var(--shadow);
                   color:var(--pale); border-radius:3px; padding:4px 0; cursor:pointer;
                   font:inherit; font-size:12px; }}
  .score button.on {{ background:var(--pick); border-color:var(--pick); color:#141013;
                      font-weight:600; }}
  input.note {{ width:100%; margin-top:6px; background:#0f131b; border:1px solid var(--shadow);
                color:var(--text); border-radius:3px; padding:5px 7px; font:inherit; font-size:12px; }}
  .ph {{ aspect-ratio:1; display:grid; place-items:center; color:var(--lit);
         background:#10151d; border-radius:3px; font-size:12px; }}
  @media (max-width:1100px) {{ .row {{ grid-template-columns:repeat(2,1fr); }} }}
</style></head><body><main>
<h1>Three textures, five models</h1>
<p class="sub">The same prompts that went to the local model, sent to five hosted ones through
OpenRouter. Each card is the model's 1024 px image, then that image crushed to 64 px and tiled
3×3 — the honest view — with the gate's numbers under it. Score 1–5 with the keys or the buttons,
say why if you want, and download the JSON when you are done. {count} images, ${total} spent.</p>

<div class="bar">
  <span><b class="done">0</b> / {count} scored</span>
  <button id="json">Download scores</button>
  <span>keys: 1–5 scores the focused card, 0 clears it</span>
</div>
{rows}
</main>
<script>
const KEY = 'rig-bakeoff-v1';
const store = JSON.parse(localStorage.getItem(KEY) || '{{}}');
const cards = [...document.querySelectorAll('.card[data-p]')];

function paint() {{
  let done = 0;
  for (const card of cards) {{
    const id = card.dataset.p + '|' + card.dataset.m;
    const entry = store[id] || {{}};
    card.querySelectorAll('.score button').forEach(b => {{
      b.classList.toggle('on', Number(b.dataset.s) === entry.score);
    }});
    const note = card.querySelector('.note');
    if (note.value !== (entry.note || '')) note.value = entry.note || '';
    card.classList.toggle('picked', Boolean(entry.score));
    if (entry.score) done++;
  }}
  document.querySelector('.done').textContent = done;
  localStorage.setItem(KEY, JSON.stringify(store));
}}

function set(id, patch) {{
  store[id] = Object.assign({{}}, store[id] || {{}}, patch);
  paint();
}}

cards.forEach(card => {{
  const id = card.dataset.p + '|' + card.dataset.m;
  card.querySelectorAll('.score button').forEach(button => {{
    button.addEventListener('click', () => set(id, {{score: Number(button.dataset.s)}}));
  }});
  card.querySelector('.note').addEventListener('input', e => set(id, {{note: e.target.value}}));
}});

document.addEventListener('keydown', e => {{
  const card = document.activeElement && document.activeElement.closest('.card[data-p]');
  if (!card) return;
  if (/^[1-5]$/.test(e.key)) {{
    set(card.dataset.p + '|' + card.dataset.m, {{score: Number(e.key)}});
    e.preventDefault();
  }}
  if (e.key === '0') set(card.dataset.p + '|' + card.dataset.m, {{score: null}});
}});

document.getElementById('json').addEventListener('click', () => {{
  const blob = new Blob([JSON.stringify(store, null, 1)], {{type: 'application/json'}});
  const link = document.createElement('a');
  link.href = URL.createObjectURL(blob);
  link.download = 'rig-bakeoff-scores.json';
  link.click();
}});

paint();
</script></body></html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry", action="store_true", help="say what it would cost and stop")
    parser.add_argument("--page-only", action="store_true", help="rebuild the sheet, fetch nothing")
    parser.add_argument("--set", choices=["first", "wasteland", "wasteland2"], default="first",
                        help="which material set to test")
    parser.add_argument("--models", default=None,
                        help="comma-separated model labels; default is all of them")
    args = parser.parse_args()

    global SET, MODELS
    SET = args.set
    if args.models:
        wanted = set(args.models.split(","))
        MODELS = [m for m in MODELS if m[0] in wanted]
        if not MODELS:
            raise SystemExit(f"no such model: {args.models}")
    manifest_path = out_dir() / "manifest.json"

    if args.dry:
        count = len(prompts())
        print(f"{count} materials × {len(MODELS)} models = {count * len(MODELS)} images")
        for label, slug in MODELS:
            print(f"  {label:<18} {slug}")
        print("cost is reported per image by the API; run it and the sheet totals it")
        return

    if not args.page_only:
        fetch(manifest_path)
    page(manifest_path)


if __name__ == "__main__":
    main()
