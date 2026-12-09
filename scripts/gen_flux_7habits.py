#!/usr/bin/env python3
"""「성공하는 사람들의 7가지 습관」(스티븐 코비) Flux 무드 이미지 배치 생성
거위와 황금알(P/PC) → 지하철 아버지·등대(패러다임 전환) → 의존·독립·상호의존 → 7가지 습관 은유
(선택·나침반 대신 길·소중한 것 먼저·승승·경청·시너지·톱날 갈기) → 쇄신의 네 차원(몸·마음·정신·관계).
⚠️ 사무실 모니터·달력·시계·책·지도·나침반·포스터는 글자·숫자가 붙는다 → 자연·농장·집·클로즈업 위주
([[project_flux_text_problem]]). 사진풍 35mm BASE(모서리 서명 0).
    SEED_BASE=96000 .venv/bin/python scripts/gen_flux_7habits.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/The_7_Habits_of_Highly_Effective_People_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, soft natural daylight, shallow depth of field, "
        "bright enough to see clearly, not dark, warm earthy tones with fresh green and sky blue, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no signs, no watermark, no signature")
FARMER = "a weathered farmer in his fifties with a grey stubble beard, wearing a plain brown work shirt and a straw-colored wide-brim hat"
FATHER = "a tired man in his forties with messy brown hair and sad eyes, wearing a plain dark coat"
WOMAN = "a calm woman in her thirties with dark hair tied back, wearing a plain cream sweater"
MAN = "a thoughtful man in his late thirties with short dark hair, wearing a plain blue shirt with rolled sleeves"
WOODCUTTER = "a sweaty woodcutter in his forties with a short beard, wearing a plain checkered flannel shirt"

SCENES = [
    # 거위와 황금알 (P/PC)
    "a white goose sitting on a straw nest in a rustic wooden barn, soft morning light through the boards",
    "close-up of a single shining golden egg lying in a straw nest, warm light, shallow depth of field",
    f"{FARMER} kneeling in a barn holding a golden egg in his palm with amazed eyes, dusty sunbeams",
    f"{FARMER} looking greedily at a white goose in a barn, shadowed face, tense mood",
    "an empty straw nest in a quiet barn, a few white feathers scattered, melancholy soft light",
    "a healthy white goose walking freely on green grass beside a pond, sunny farm",
    f"{FARMER} gently feeding grain to a white goose by hand on a sunny farmyard",
    "a small family farm with a red wooden barn and green fields under a blue sky, wide shot",
    # 패러다임 전환
    f"{FATHER} sitting slumped and lost in thought on a quiet subway train seat, two small children running around him, blurred passengers",
    f"close-up of {FATHER} with tears in his eyes, looking down, soft side light",
    "a tall white lighthouse on a rocky cliff above a misty sea, soft grey light",
    "a large grey ship moving slowly through thick fog at sea, a faint lighthouse beam in the distance",
    "a pair of old round eyeglasses lying on a wooden table, the green garden behind seen sharply through the lenses",
    # 의존 → 독립 → 상호의존
    "a small child holding the hand of a parent while learning to walk on a grassy park path, seen from behind",
    "a young child riding a bicycle alone for the first time on a park path, a parent letting go behind, sunny",
    f"{MAN} standing alone on a mountain summit at sunrise, arms relaxed, looking far away",
    "a group of hikers helping each other up a steep rocky slope, reaching out hands, bright daylight",
    "a rowing team of eight rowing in perfect unison on a calm river at morning, mist on the water",
    # 습관 1 — 주도성 (자극과 반응 사이의 공간)
    f"{MAN} standing still on a rainy street holding a dark umbrella, calm face while people rush past blurred",
    f"close-up of {WOMAN} taking a deep calm breath with closed eyes, soft window light",
    "a small green sprout pushing up through cracked dry earth, close-up, warm sunlight",
    # 습관 2 — 끝을 생각하며 시작하라
    "an architect's hands drawing simple pencil lines of a house on a blank white sheet, close-up, no writing",
    "a stone path winding through green hills toward a distant bright horizon, wide shot",
    f"{WOMAN} standing at the edge of a quiet lake at dawn, looking toward the far shore, calm reflection",
    "a builder laying the first stone of a foundation on a sunny construction site, close-up of hands",
    # 습관 3 — 소중한 것을 먼저 하라 (큰 돌 먼저)
    "close-up of hands placing large smooth stones into a glass jar first, small pebbles and sand beside it on a wooden table",
    f"{MAN} switching off his phone and putting it face down, then smiling at his young daughter beside him, warm home light",
    f"{WOMAN} watering a small vegetable garden in the early morning, peaceful, dew on leaves",
    # 습관 4 — 승승을 생각하라
    "two people shaking hands warmly across a wooden table in a bright room, close-up of hands, friendly",
    "two neighbors working together to build a wooden fence between their gardens, smiling, sunny",
    "an orange cut in half on a wooden cutting board, two hands each taking a half, close-up",
    # 습관 5 — 먼저 이해하고 다음에 이해시켜라
    f"{WOMAN} listening attentively to a teenage girl talking on a sofa, leaning forward with warm eyes",
    f"{FATHER} sitting on a porch step listening quietly to his teenage son, both looking at the garden",
    "close-up of an older woman's hand gently holding a young woman's hand on a kitchen table, comforting",
    "two friends talking quietly on a park bench under autumn trees, one listening intently",
    # 습관 6 — 시너지를 내라
    "a flock of geese flying in a V formation across a clear blue sky",
    "two trees with intertwined roots and branches growing together on a hill, wide shot",
    "a group of people of different ages building a wooden house together, carrying beams, sunny",
    "many hands stacked together over a wooden table in a team gesture, close-up, warm light",
    # 습관 7 — 끊임없이 쇄신하라 (톱날을 갈아라)
    f"{WOODCUTTER} sawing a thick tree trunk in a forest, exhausted, sweat on his brow",
    f"{WOODCUTTER} sitting on a log carefully sharpening the teeth of a hand saw with a file, calm, forest light",
    "close-up of a freshly sharpened saw blade glinting in sunlight, sawdust in the air",
    f"{WOMAN} jogging along a forest trail in the morning, sunbeams through trees",
    f"{MAN} sitting quietly in meditation on a wooden deck facing a misty lake at dawn",
    f"{WOMAN} reading by a sunny window with a cup of tea, the book cover turned away, soft light",
    "a family having a picnic on green grass under a large tree, laughing together, summer afternoon",
    # 내면에서 외면으로
    "a single stone dropped into a still pond creating widening circular ripples, close-up, soft light",
    "an old oak tree with deep strong roots visible on a riverbank, green leaves above, wide shot",
]
SCENES2 = []

def generate(prompt: str, seed: int) -> bytes | None:
    body = json.dumps({
        "prompt": prompt, "width": 1920, "height": 1080, "steps": 4, "seed": seed
    }).encode()
    req = urllib.request.Request(FLUX, data=body,
                                 headers={"Content-Type": "application/json"})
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
    for i, scene in enumerate(SCENES2 if os.environ.get("SCENESET") == "2" else SCENES, 1):
        prompt = f"{BASE}. {scene}"
        for k in range(per):
            seed = int(os.environ.get("SEED_BASE", "96000")) + i * 100 + k * 7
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
