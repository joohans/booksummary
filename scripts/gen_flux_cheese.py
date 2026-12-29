#!/usr/bin/env python3
"""「누가 내 치즈를 옮겼을까」(스펜서 존슨) Flux 무드 이미지 배치 생성
우화 — 돌벽 미로 · 생쥐 둘(스니프·스커리) · 꼬마 인간 둘(헴·허) · 치즈 창고 · 벽의 글(글자는 그리지 않는다).
따뜻한 미니어처(스톱모션) 톤. 인물은 옷 색으로 구분: 헴=빨간 조끼, 허=파란 조끼.
⛔ 벽 글씨·표지판·지도·시계 금지(깨진 글자). 검수: 축소 시트(글자) → scripts/anatomy_sheet.py(인체).
    SEED_BASE=105000 .venv/bin/python scripts/gen_flux_cheese.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Who_Moved_My_Cheese_flux"))   # 검수 후 옮긴다

BASE = ("handcrafted stop-motion miniature film still, warm soft light, bright and clear, shallow depth of field, "
        "gentle storybook mood, natural textures, smooth plain surfaces, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no watermark, no signature")
HEM = "a small stocky middle-aged man puppet with a grey moustache, wearing a red knitted vest and brown trousers"
HAW = "a small slim young man puppet with messy brown hair, wearing a blue knitted vest and beige trousers"
MICE = "two small realistic brown mice"

SCENES = [
    # 미로
    "a vast maze of smooth pale stone walls seen from above, soft morning light, no people",
    "a long narrow corridor between tall smooth pale stone walls, warm light at the far end, no people",
    "a fork in a stone maze corridor, two paths, one bright and one shadowed, no people",
    "a sunlit corner of a smooth stone maze with soft dust in the light, no people",
    # 생쥐
    f"{MICE} running side by side along a pale stone corridor, low angle",
    "one small realistic brown mouse sniffing the air, whiskers in focus, stone corridor blurred behind, close-up",
    "one small realistic brown mouse running fast along a stone corridor, side view",
    f"{MICE} sitting beside a big yellow wedge of cheese, close-up",
    "a tiny pair of white running shoes tied together by the laces on a stone floor, close-up",
    # 가득한 창고
    "a stone storeroom filled with a mountain of golden cheese wheels and wedges, warm light, no people",
    "a big wedge of yellow cheese with holes on a wooden board, warm light, extreme close-up",
    "stacks of round golden cheese wheels, warm window light, close-up",
    f"{HEM} standing proudly in front of a tall pile of golden cheese, hands behind his back, medium shot",
    f"{HAW} smiling happily in front of a tall pile of golden cheese, head and shoulders",
    f"{HEM} asleep in a small armchair beside a pile of cheese, medium shot",
    "two small pairs of slippers on a stone floor beside a wedge of cheese, close-up",
    # 사라진 치즈
    "a completely empty stone storeroom with only a few yellow crumbs on the floor, cool pale light, no people",
    "a few tiny crumbs of yellow cheese on a bare stone floor, extreme close-up",
    f"{HEM} shouting angrily, head and shoulders, bare stone wall behind",
    f"{HAW} with wide shocked eyes, head and shoulders, bare stone wall behind",
    f"{HEM} sitting alone on the floor of an empty stone room, back against the wall, gloomy face, medium shot",
    f"{HAW} sitting on the floor of an empty stone room, thinking, medium shot",
    "an empty wooden cheese board with a few crumbs on a stone floor, cool light, close-up",
    # 허의 결심·여정
    f"{HAW} laughing out loud with closed eyes, head and shoulders, bare stone wall behind, warm light",
    "a small pair of brown running shoes on a stone doorstep in morning light, close-up",
    f"{HAW} walking away alone down a long stone corridor toward a warm light, seen from behind, wide shot",
    f"{HAW} standing at a dark corridor entrance looking worried, seen from the side, medium shot",
    f"{HAW} running happily along a bright stone corridor, seen from behind, wide shot",
    f"{HAW} looking up at a tall bare stone wall, seen from behind, medium shot",
    "a small piece of white chalk lying on a stone floor beside a bare stone wall, close-up",
    "a single small piece of yellow cheese on a stone floor in a beam of light, close-up",
    "another empty stone storeroom, dusty floor, pale light, no people",
    f"{HAW} with a hopeful smile, warm light on his face, head and shoulders, bare stone wall behind",
    f"{HEM} turning his head away stubbornly with a frown, head and shoulders, bare stone wall behind",
    # 새 치즈
    "a stone archway glowing with golden light at the end of a dark maze corridor, no people",
    "a huge bright storeroom with towering piles of many kinds of cheese, yellow, white and orange, golden light, no people",
    f"{MICE} sitting on top of a big round cheese wheel, golden light, close-up",
    f"{HAW} standing small before a gigantic glowing mountain of cheese, seen from behind, wide shot",
    f"{HAW} laughing with joy, golden light, head and shoulders, cheese wheels blurred behind",
    "assorted wedges of white, yellow and orange cheese on a wooden table, warm light, close-up",
    "a tiny pair of running shoes hanging by the laces from a wooden peg on a bare stone wall, warm light, close-up",
    f"{HAW} looking back toward a stone corridor from a bright doorway, hopeful, seen from the side, medium shot",
    # 현실의 비유
    "sunrise over a hedge maze garden, long soft shadows, aerial view, no people",
    "an open wooden door at the end of a stone corridor leading to a bright green meadow, no people",
]


def generate(prompt: str, seed: int) -> bytes | None:
    body = json.dumps({
        "prompt": prompt, "width": 1920, "height": 1080, "steps": 4, "seed": seed
    }).encode()
    req = urllib.request.Request(FLUX, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return base64.b64decode(json.loads(r.read())["image_base64"])
    except Exception as e:
        print(f"   ❌ {e}", flush=True)
        return None


def main() -> None:
    per = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    OUT.mkdir(parents=True, exist_ok=True)
    made = 0
    t0 = time.time()
    for i, scene in enumerate(SCENES, 1):
        prompt = f"{BASE}. {scene}"
        for k in range(per):
            seed = int(os.environ.get("SEED_BASE", "105000")) + i * 100 + k * 7
            if (OUT / f"mood_f{i:02d}_{k+1}.jpg").exists():   # 이어서 실행
                continue
            img = generate(prompt, seed)
            if not img:
                continue
            path = OUT / f"mood_f{i:02d}_{k+1}.jpg"
            path.write_bytes(img)
            made += 1
            print(f"[{made}] {path.name}  ({time.time()-t0:.0f}s)  {scene[:50]}", flush=True)
    print(f"\n✅ {made}장 생성 / {time.time()-t0:.0f}초", flush=True)


if __name__ == "__main__":
    main()
