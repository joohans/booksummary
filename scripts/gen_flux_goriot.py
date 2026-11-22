#!/usr/bin/env python3
"""「고리오 영감」(발자크) Flux 무드 이미지 배치 생성

1819년 파리 → 낡은 하숙집(식당·계단·다락방) → 고리오 영감(가장 좋은 방 → 다락방, 은그릇을 비틀어 녹임)
→ 화려하게 차려입은 두 딸의 방문 → 라스티냐크(시골 청년, 촛불 아래 공부) → 사촌 귀부인의 저택·무도회
→ 보트랭의 유혹 → 빅토린 → 체포 → 딸들의 다툼 → 병상의 고리오 → 장례(빈 마차) → 언덕 위에서 파리를 내려다보는 라스티냐크.
글자 차단은 소재 선택으로 한다 ([[project_flux_text_problem]]) — 상점 간판·거리·편지·지폐·묘비는 글자가 붙으므로 쓰지 않는다.
파리 전경은 「1810s, no tower」— 에펠탑 시대착오 방지. BASE 는 사진풍 「35mm period film still」.

    SEED_BASE=81000 .venv/bin/python scripts/gen_flux_goriot.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Father_Goriot_flux"))   # 검수 후 옮긴다

BASE = ("35mm period film still, 1810s French period film, natural daylight, "
        "bright enough to see clearly, not dark, light film grain, "
        "no logos, no text, no letters, no signs, no writing anywhere, no watermark, no signature")

GORIOT = ("a frail stooped French old man around seventy with thin white hair, sunken cheeks and gentle sad eyes, "
          "wearing a threadbare brown frock coat")
RICH_GORIOT = ("a stout prosperous French man around sixty with grey hair and a round contented face, "
               "wearing a fine blue frock coat and a white cravat")
RASTIGNAC = ("a handsome French young man of twenty-one with dark wavy hair and an eager face, "
             "wearing a plain dark brown frock coat and a white cravat")
VAUTRIN = ("a broad-shouldered French man around forty with red-dyed hair, thick sideburns and a sly confident smile, "
           "wearing a green frock coat")
ANASTASIE = ("a tall proud beautiful French woman around thirty with dark hair in an elaborate Regency style, "
             "wearing a rich crimson silk empire-waist gown and diamonds")
DELPHINE = ("a slender pretty French woman around twenty-eight with blonde curls in a Regency style, "
            "wearing a pale blue silk empire-waist gown and pearls")
VICTORINE = "a pale shy French girl of eighteen with fair hair, wearing a simple grey empire-waist dress"
BEAUSEANT = ("an elegant melancholy French aristocratic lady around thirty with dark hair and a long neck, "
             "wearing a white silk empire-waist gown")
LANDLADY = "a plump French widow around fifty with a lace cap and a sour face, wearing a faded flowered dress and apron"

SCENES = [
    # 하숙집
    "the exterior of a shabby narrow three-storey stone boarding house with green shutters and a small walled garden with a lime tree, 1810s Paris, overcast daylight",
    "a shabby boarding house dining room with a long worn oak table, mismatched chairs and faded wallpaper, pale daylight",
    f"lodgers eating soup at a long worn table in a shabby boarding house dining room, {LANDLADY} serving, soft daylight",
    f"close-up of {LANDLADY} counting coins at a worn table, shallow depth of field, soft daylight",
    "a dark narrow wooden staircase climbing up through a shabby old house, light from a small window above",
    # 고리오
    f"{RICH_GORIOT} standing proudly in a comfortable first-floor room with good furniture and silver on the table, soft daylight",
    f"{GORIOT} sitting alone on a narrow iron bed in a bare attic room with a sloping ceiling and a tiny window, pale daylight",
    f"close-up of {GORIOT} looking down sadly, shallow depth of field, soft daylight",
    f"close-up of old hands twisting a silver dish into a lump, shallow depth of field, candlelight and daylight",
    f"{GORIOT} sitting at the end of the boarding house table while other lodgers mock him, soft daylight",
    f"{GORIOT} looking out of a small attic window over grey Paris rooftops, pale daylight",
    # 두 딸
    f"{ANASTASIE} in a dark cloak arriving at a shabby house door, looking around nervously, soft daylight",
    f"{DELPHINE} in an elegant carriage with a fur wrap, looking out of the window, soft daylight",
    f"{GORIOT} gazing with adoration at {DELPHINE} in a bare attic room, soft daylight",
    f"close-up of {ANASTASIE} with a cold proud expression, shallow depth of field, soft light",
    # 라스티냐크
    f"{RASTIGNAC} studying by a single candle at a small table in a plain boarding house room, warm light, bright enough",
    f"close-up of {RASTIGNAC} looking up with ambition in his eyes, shallow depth of field, soft daylight",
    f"{RASTIGNAC} walking along a misty Paris riverbank with old stone bridges in the distance, 1810s, no tower, soft morning light",
    f"{RASTIGNAC} being received by {BEAUSEANT} in a grand gilded drawing room with tall windows, soft daylight",
    f"close-up of {BEAUSEANT} giving advice with a sad knowing smile, shallow depth of field, soft light",
    "a glittering Regency ballroom with crystal chandeliers, gilded mirrors and couples in empire-waist gowns dancing, warm bright light",
    f"{RASTIGNAC} standing awkwardly at the edge of a glittering Regency ballroom, warm bright light",
    f"{RASTIGNAC} bowing to {ANASTASIE} in a grand drawing room, soft daylight",
    f"{RASTIGNAC} and {DELPHINE} sitting together in a theatre box with red velvet curtains, warm light",
    # 보트랭
    f"{VAUTRIN} leaning towards {RASTIGNAC} in a small walled garden under a lime tree, speaking in a low voice, soft daylight",
    f"close-up of {VAUTRIN} with a sly confident smile, shallow depth of field, soft daylight",
    f"close-up of {RASTIGNAC} torn and troubled, shallow depth of field, soft daylight",
    f"close-up of {VICTORINE} looking shyly down at the boarding house table, shallow depth of field, soft daylight",
    "two men in frock coats facing each other with pistols in a misty park at dawn, wide shot, soft hazy light",
    f"{VAUTRIN} seized by policemen in dark coats in the boarding house dining room, dramatic, soft daylight",
    # 몰락
    f"{ANASTASIE} and {DELPHINE} quarrelling bitterly in a bare attic room while {GORIOT} watches in despair, soft daylight",
    f"{GORIOT} lying ill in a narrow iron bed in a bare attic room, {RASTIGNAC} sitting beside him, pale daylight",
    f"close-up of {GORIOT} lying ill on a pillow with his eyes half open, shallow depth of field, pale soft light",
    f"close-up of an old hand stretched out on a white sheet, shallow depth of field, pale soft light",
    "an empty attic room with a narrow bed and a single burnt-out candle on a chair, pale morning light",
    f"close-up of {DELPHINE} weeping alone in a luxurious bedroom, shallow depth of field, soft light",
    # 장례와 결말
    "a plain wooden coffin on a simple cart pulled by one horse along a muddy road, grey sky, 1810s",
    "two empty elegant black carriages with no passengers following a poor funeral cart, grey daylight",
    f"{RASTIGNAC} standing alone with a servant beside a fresh earth grave mound under bare trees, grey daylight",
    f"close-up of {RASTIGNAC} with tears in his eyes, shallow depth of field, grey soft light",
    f"{RASTIGNAC} standing on a hilltop among trees looking down at the grey rooftops of 1810s Paris at dusk, no tower, wide shot, soft golden light",
    "the rooftops and church domes of 1810s Paris seen from a hill at dusk, river in the distance, no tower, soft golden light",
    f"close-up of {RASTIGNAC} with a hard determined expression, Paris in the background, shallow depth of field, golden light",
    f"{RASTIGNAC} walking down a hill towards the city at dusk, wide shot, soft golden light",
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
    for i, scene in enumerate(SCENES, 1):
        prompt = f"{BASE}. {scene}"
        for k in range(per):
            seed = int(os.environ.get("SEED_BASE", "81000")) + i * 100 + k * 7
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
