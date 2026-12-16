#!/usr/bin/env python3
"""Flux 장면 이미지 인체 검수 시트 — 손·자세 장면만 골라 크게 본다.

배경: 6열 축소 시트(384px)로는 손가락 개수·꼬인 다리가 안 보인다.
2026-12-14·16 공개편 2편(우리가 빛의 속도로…·쇼코의 미소)에서
시청자(가족)가 손가락·다리 이상을 먼저 찾았다.

gen_flux_*.py 의 SCENES 문구에 손·자세·인물 키워드가 있는 장면의 이미지(mood_fNN_*.jpg)를
2×2(장당 960×540) 시트로 만든다. 글자 검수(축소 시트) 다음에 이 시트를 눈으로 본다.

    .venv/bin/python scripts/anatomy_sheet.py scripts/gen_flux_x.py assets/images/X_flux /tmp/anat_x
    (SCENESET=2 이면 SCENES2 기준)

인물이 나오는 장면은 모두 잡는다(12/16 「스카프 매기」·「립스틱 바르기」가 손 키워드에서 빠진 것을 보고 확대).
검수 기준: 손가락 수·관절 방향, 손과 물건의 맞물림(찻잔·봉투), 앉거나 누운 자세의 다리·발 개수,
두 사람이 닿는 부분(포옹·악수)의 팔 개수. 이상하면 _reject/ 로 옮긴다.
"""
import importlib.util
import os
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw

KEYWORDS = re.compile(
    r"\b(hands?|fingers?|palms?|fists?|holding|holds|hold|grasp\w*|clasp\w*|reaching|touch\w*|pressed|"
    r"pour\w*|writing|sewing|knitting|cup|teacup|envelope|letter|"
    r"sitting|seated|sits|kneel\w*|crouch\w*|squat\w*|lying|lies|curled|"
    r"legs?|feet|foot|barefoot|embrac\w*|hug\w*|holding hands|handshake|dancing|"
    r"two people|couple|together|tying|putting|"
    r"boy|girl|man|men|woman|women|child|children|person|people|priest|monk)\b",
    re.I,
)
TW, TH = 960, 540


def load_scenes(script: Path):
    spec = importlib.util.spec_from_file_location("flux_gen", script)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SCENES2 if os.environ.get("SCENESET") == "2" else mod.SCENES


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)
    script, img_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    out_dir.mkdir(parents=True, exist_ok=True)
    scenes = load_scenes(script)

    picked = []
    for i, scene in enumerate(scenes, 1):
        hits = sorted({m.group(0).lower() for m in KEYWORDS.finditer(scene)})
        if not hits:
            continue
        for f in sorted(img_dir.glob(f"mood_f{i:02d}_*.jpg")):
            picked.append((f, ",".join(hits[:4])))

    print(f"장면 {len(scenes)}개 중 손·자세 키워드 이미지 {len(picked)}장")
    for n in range(0, len(picked), 4):
        sheet = Image.new("RGB", (TW * 2, (TH + 24) * 2), "white")
        dr = ImageDraw.Draw(sheet)
        for j, (f, hits) in enumerate(picked[n:n + 4]):
            im = Image.open(f).convert("RGB").resize((TW, TH))
            x, y = (j % 2) * TW, (j // 2) * (TH + 24)
            sheet.paste(im, (x, y + 24))
            dr.text((x + 6, y + 5), f"{f.stem}  [{hits}]", fill="black")
        out = out_dir / f"anat_{n // 4 + 1:02d}.jpg"
        sheet.save(out, quality=88)
        print(out)


if __name__ == "__main__":
    main()
