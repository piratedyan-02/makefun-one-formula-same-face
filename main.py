#!/usr/bin/env python3
"""Write one text to /output/entry.txt.

Entry for the make.fun bounty "One Formula, Same Face: A Reusable AI Image Recipe" ($2,
https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631), by @piratedyan-02.
Gate: 1-1000 characters, UTF-8. 697 characters: a reusable AI image formula locking face, style and light, with template slots, three scenes and a drift checklist.
Fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "LOCK: [CHARACTER: Mara, 34, copper bob, green eyes, freckle left cheek, scar through right brow] + [STYLE: grainy 35mm, muted teal-amber] + [LIGHT: single soft window key, left, golden hour]. TEMPLATE: '{CHARACTER}, {OUTFIT}, {POSE}, in {PLACE}, {STYLE}, {LIGHT}, eye-level, 85mm, no text, no extra people.' SAME FACE, 3 SCENES: 1) Mara in a raincoat, laughing, neon Tokyo alley. 2) Mara in a spacesuit, helmet under arm, lunar hangar. 3) Mara in a linen dress, reading, sunlit Lisbon cafe. CHECKLIST: same freckle/scar/eye colour? hair length unchanged? light still from the left? teal-amber palette, no neon creep? hands/extra faces clean? If any fails, re-roll with seed fixed and denoise 0.35."

def main() -> None:
    assert 1 <= len(LINE) <= 1000
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
