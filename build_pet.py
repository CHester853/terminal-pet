"""Build a Codex/Orca pet bundle from Procreate PNG frames.

Usage: python3 build_pet.py <frames_dir> <pet_id> "<Display Name>" ["<description>"]

Frames: <state>.png (Animated PNG works) or <state>_1.png, <state>_2.png ... (192x208).
A state with no frames reuses the idle frames. Frames repeat to fill the row.
Output: ~/.codex/pets/<pet_id>/ and pets/<pet_id>/ next to this script, each with pet.json + spritesheet.webp
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageSequence

W, H = 192, 208
ROWS = [("idle", 6), ("running-right", 8), ("running-left", 8), ("waving", 4),
        ("jumping", 5), ("failed", 8), ("waiting", 6), ("running", 6), ("review", 6)]


def frames_for(src: Path, state: str):
    files = [f for f in src.glob("*.png") if re.fullmatch(rf"{re.escape(state)}(_\d+)?", f.stem)]
    files.sort(key=lambda f: int(m.group(1)) if (m := re.search(r"_(\d+)$", f.stem)) else 0)
    # An Animated PNG from Procreate holds every frame in one file.
    return [fr.convert("RGBA") for f in files for fr in ImageSequence.Iterator(Image.open(f))]


def build(src: Path, pet_id: str, name: str, description: str) -> Path:
    idle = frames_for(src, "idle")
    if not idle:
        sys.exit(f"no idle.png or idle_1.png in {src}")
    sheet = Image.new("RGBA", (W * 8, H * len(ROWS)), (0, 0, 0, 0))
    for row, (state, count) in enumerate(ROWS):
        frames = frames_for(src, state) or idle
        if state == "running-left" and not frames_for(src, state):
            frames = [f.transpose(Image.FLIP_LEFT_RIGHT) for f in frames_for(src, "running-right") or idle]
        for col in range(count):
            f = frames[col % len(frames)]
            if f.size != (W, H):
                f = f.resize((W, H), Image.LANCZOS)
            sheet.paste(f, (col * W, row * H), f)
    manifest = json.dumps({
        "id": pet_id, "displayName": name, "description": description,
        "spritesheetPath": "spritesheet.webp", "spriteVersionNumber": 1}, indent=2) + "\n"
    # Installed copy for Codex/Orca, plus a copy kept in this repo.
    for out in (Path.home() / ".codex" / "pets" / pet_id, Path(__file__).parent / "pets" / pet_id):
        out.mkdir(parents=True, exist_ok=True)
        sheet.save(out / "spritesheet.webp", "WEBP", lossless=True)
        (out / "pet.json").write_text(manifest)
    return out


if __name__ == "__main__":
    if len(sys.argv) not in (4, 5):
        sys.exit(__doc__)
    name = sys.argv[3]
    description = sys.argv[4] if len(sys.argv) == 5 else f"{name}, drawn in Procreate."
    out = build(Path(sys.argv[1]), sys.argv[2], name, description)
    check = Image.open(out / "spritesheet.webp")
    assert check.size == (1536, 1872), check.size
    print(f"built {out}")
