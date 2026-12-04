#!/usr/bin/env python3
"""「모래의 여자」(아베 고보) Flux 무드 이미지 배치 생성

1950년대 일본 바닷가 사구 마을 → 사람·건물 간판 없이 모래·바다·빛·클로즈업 위주:
사구와 바다 → 곤충 채집(좀길앞잡이) → 모래 구덩이 속 외딴집·줄사다리 → 흘러내리는 모래·삽질 →
물 양동이·바구니 → 탈출(구덩이 벽 기어오르기·사구 질주·늪 모래) → 까마귀 덫 「희망」·물이 스며 나오는 통 →
여자의 이송·남겨진 줄사다리 → 바다를 바라보는 남자 → 구덩이로 돌아감.
⚠️ 마을 거리·간판·라디오(상표)는 글자가 붙는다 → 쓰지 않는다. 밤 장면은 어둡다 → 낮·해 질 녘 밝은 빛으로 ([[project_flux_text_problem]]).

    SEED_BASE=90000 .venv/bin/python scripts/gen_flux_dunes.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/The_Woman_in_the_Dunes_flux"))   # 검수 후 옮긴다

BASE = ("35mm period film still, 1950s rural Japan by the sea, quiet tense atmosphere, soft natural daylight, "
        "shallow depth of field, bright enough to see clearly, not dark, warm sandy tones, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no watermark, no signature")

MAN = ("a slim Japanese man of about thirty with short black hair, wearing a plain white short-sleeved shirt "
       "and khaki trousers")
WOMAN = ("a quiet Japanese woman of about thirty with black hair tied back, wearing a plain faded indigo cotton "
         "work kimono with sleeves tied up")
ELDER = "an elderly Japanese village man with short grey hair, wearing a plain grey work jacket"

SCENES = [
    # 사구와 바다
    "vast rolling coastal sand dunes under a pale blue sky with wind ripples on the sand, wide shot",
    "a grey-blue sea with gentle waves seen beyond the crest of a sand dune, wide shot",
    "wind blowing fine sand off the sharp crest of a dune in a thin veil, close-up",
    "macro close-up of fine sand grains glittering in sunlight",
    "wind-made ripple patterns on smooth sand, low sunlight casting soft shadows, close-up",
    # 곤충 채집
    f"{MAN} walking alone across the dunes carrying a canvas shoulder bag and a long insect net, wide shot",
    "macro close-up of a small green metallic tiger beetle on sand",
    f"{MAN} crouching on the sand peering closely at the ground with a magnifying glass, close-up",
    f"close-up of the hands of {MAN} holding a small glass collecting jar",
    # 모래 구덩이 속 외딴집
    "a small old weathered wooden house sitting at the bottom of a deep steep-walled sand pit, seen from the rim above, wide shot",
    "a rope ladder hanging down the steep wall of a deep sand pit, bright daylight, close-up",
    f"{ELDER} standing on the rim of a sand pit looking down, wide shot",
    f"{WOMAN} standing in the doorway of an old wooden house half buried in sand, looking up shyly",
    "the bare interior of an old wooden house with tatami floor covered in a thin layer of sand, soft window light",
    # 흘러내리는 모래
    "fine sand trickling down from cracks in an old wooden ceiling in thin streams, light beams, close-up",
    "sand slowly sliding down the steep wall of a pit like a waterfall, close-up",
    f"{WOMAN} shoveling sand with a wooden shovel at the bottom of a sand pit in bright late afternoon light",
    f"{MAN} and {WOMAN} shoveling sand together at the bottom of a sand pit, wide shot",
    "an old wooden shovel stuck in a pile of sand, soft light, close-up",
    "baskets of sand being hauled up the side of a sand pit on ropes, bright daylight",
    # 갇힘·물
    "an empty rope ladder end lying on the sand at the rim of a pit, the ladder pulled up, close-up",
    f"{MAN} looking up desperately at the high sand walls of a pit, low angle",
    "a wooden water bucket lowered on a rope into a sand pit, close-up",
    "close-up of a dented metal kettle and two plain cups on a low wooden table dusted with sand",
    f"{WOMAN} sleeping on a thin futon with a white cloth over her face, sand on the floor, soft daylight",
    f"close-up of {MAN}'s face beaded with sweat and dusted with sand, exhausted",
    # 탈출
    f"{MAN} clawing his way up a steep sand wall, sand cascading down around him",
    f"{MAN} running desperately across sand dunes at dusk, sky still bright orange, wide shot",
    f"{MAN} sinking up to his waist in soft wet sand in a marshy hollow, struggling, wide shot",
    "villagers silhouetted on the crest of a dune holding ropes, bright dusk sky, wide shot",
    f"{MAN} lying exhausted on the sand at the bottom of the pit, seen from above",
    # 희망·물
    "a black crow perched on the rim of a sand pit against a pale sky",
    "a wooden barrel buried in sand at the bottom of a pit, close-up",
    "clear water seeping up and pooling in the bottom of a wooden barrel buried in damp sand, close-up",
    f"close-up of {MAN}'s hands cupping clear water drawn from damp sand",
    f"{MAN} kneeling over a wooden barrel in the sand, studying it intently with a faint smile",
    "damp dark sand with tiny droplets of water glistening, macro",
    # 일상·관계
    f"{WOMAN} smiling faintly while threading beads by a window, soft light, close-up",
    f"{MAN} and {WOMAN} sitting quietly at a low table eating a simple meal, soft window light",
    "a small hand mirror lying on a tatami mat, sand grains around it, close-up",
    f"{WOMAN} looking out of the doorway at the sand wall with a calm expression",
    # 결말
    f"{WOMAN} being carried up out of a sand pit on a stretcher by villagers, rope ladder, bright daylight, wide shot",
    "a rope ladder left hanging down into an empty sand pit, morning light, wide shot",
    f"{MAN} standing on top of a sand dune looking out at the sea, wind in his hair, wide shot",
    f"{MAN} climbing back down a rope ladder into a sand pit, seen from above",
    f"{MAN} seen from behind walking toward a small wooden house at the bottom of a sand pit",
    "an endless expanse of sand dunes meeting the sea under a wide bright sky, wide shot",
    "footprints in the sand slowly being erased by the wind, close-up",
]

# 2차(필요 시)
SCENES2 = [
]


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
            seed = int(os.environ.get("SEED_BASE", "87000")) + i * 100 + k * 7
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
