#!/usr/bin/env python3
"""「자기 앞의 생」(에밀 아자르) Flux 무드 이미지 배치 생성
1970년 파리 벨빌 — 엘리베이터 없는 낡은 아파트 계단 → 모모와 로자 아줌마 → 하밀 할아버지(찻집·양탄자)
→ 롤라 아줌마·이웃들 → 우산 인형 아르튀르·강아지 → 쇠약해지는 로자(창가·사진·옛 기억) → 지하실 피난처(촛불·의자)
→ 화장·향수 → 빈 계단·새벽 지붕.
⚠️ 1970년대 파리 거리는 간판·자동차 번호판·포스터 글자가 붙는다 → 실내·계단·지붕·클로즈업 위주. 상점 정면 금지.
⛔ 책·신문·편지·사진 속 글자 금지(하밀 할아버지의 빅토르 위고 책은 그리지 않는다).
⚠️ 손 클로즈업·앉은 전신은 인체가 틀어진다(12/16) → 손 클로즈업 최소화, 검수 때 scripts/anatomy_sheet.py.
인물마다 국적·얼굴 명시, 사진풍 35mm period film still BASE. 밝기 ≥60(흐린 낮·창빛).
    SEED_BASE=99600 .venv/bin/python scripts/gen_flux_life_before_us.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/The_Life_Before_Us_flux"))   # 검수 후 옮긴다

BASE = ("35mm period film still, Paris 1970, Belleville working-class immigrant neighborhood, soft natural daylight, "
        "shallow depth of field, bright enough to see clearly, not dark, warm faded colors, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no signs, no posters, no watermark, no signature")
MOMO = ("a thin North African Arab boy of about ten with curly black hair and dark brown eyes, "
        "wearing a worn striped sweater")
ROSA = ("a very heavy elderly Jewish woman in her late sixties with grey hair in a messy bun, tired kind face, "
        "wearing a faded floral house dress")
HAMIL = ("a very old frail North African Arab man with a white beard and thick round glasses, "
         "wearing a grey djellaba and a white knitted skullcap")
LOLA = "a tall strong Senegalese woman in her thirties with short hair, bright red dress and gold earrings, warm smile"

SCENES = [
    # 벨빌·아파트
    "grey zinc rooftops and chimneys of old Paris apartment buildings under a pale morning sky, wide shot",
    "a narrow steep wooden spiral staircase in an old Paris apartment building, worn banister, light from a small window, looking up",
    "a narrow cobblestone alley in old Paris with laundry hanging between windows, no shops, soft daylight",
    f"{MOMO} sitting on worn wooden stairs in a dim stairwell lit by a small window, chin on his knees, thoughtful",
    f"{MOMO} looking out of a small attic window over grey Paris rooftops, seen from behind, soft daylight",
    # 로자 아줌마와 아이들
    f"{ROSA} slowly climbing a narrow wooden staircase, out of breath, seen from below, soft window light",
    f"{ROSA} sitting in a worn armchair in a small cluttered Paris apartment with floral wallpaper, gentle daylight, medium shot",
    "a small cluttered Paris apartment kitchen with a stove, a kettle, mismatched chairs and floral wallpaper, morning light, no people",
    f"{ROSA} and {MOMO} at a small kitchen table with bowls of soup, warm afternoon light, medium shot",
    "several small children's beds and folded blankets in a cramped attic room with sloped ceiling, soft daylight, no people",
    f"{MOMO} lying on a small bed under a sloped attic ceiling, staring at the ceiling, daylight, medium shot",
    # 하밀 할아버지
    f"{HAMIL} sitting on a low stool in front of piled rolled Persian carpets in a small dim room, warm light, medium shot",
    f"{HAMIL} and {MOMO} sitting side by side on a bench in a small Paris square with plane trees, afternoon light, wide shot",
    "small glasses of mint tea on a brass tray on a patterned carpet, close-up, warm light",
    f"{MOMO} looking up at {HAMIL}, who looks down gently, close-up of two faces, soft daylight",
    # 이웃들·롤라
    f"{LOLA} laughing on a narrow apartment landing, soft daylight, medium shot",
    f"{LOLA} tying a red scarf around the neck of {MOMO} on an apartment landing, warm light, medium shot",
    "a wooden apartment landing with several closed doors painted in faded colors, soft daylight, no people",
    # 모모의 작은 것들
    "an old black umbrella dressed up as a puppet with a face drawn on a cloth ball and a blue scarf, leaning against a wall, close-up",
    f"{MOMO} hugging a small white fluffy poodle puppy on a sidewalk bench, soft daylight, medium shot",
    "a small white fluffy poodle puppy sitting alone on old cobblestones, looking up, close-up, soft daylight",
    f"{MOMO} walking alone along a wide boulevard sidewalk under plane trees, autumn leaves, seen from behind, soft daylight",
    # 친아버지·나이
    "an old brown leather suitcase standing alone by an apartment door, soft daylight, close-up",
    f"{MOMO} standing in a doorway looking shocked, an older thin North African man in a shabby coat seen from behind in the foreground, medium shot",
    "an empty wooden chair overturned on the floor of a small old apartment, soft daylight",
    # 로자의 쇠약
    f"{ROSA} staring into the distance from a worn armchair by a window, lost in memory, soft window light, close-up",
    f"{ROSA} in front of a small mirror putting on bright red lipstick with an old-fashioned blonde wig, soft daylight, medium shot",
    "an old cracked hand mirror, a powder compact and a lipstick on a lace doily, close-up, soft daylight",
    f"{ROSA} asleep in an armchair covered with a knitted blanket, {MOMO} sitting on the floor beside her watching her, soft light",
    "a small window with a lace curtain moving in the breeze in an old Paris apartment, soft daylight",
    "faded floral wallpaper peeling in a corner of an old Paris apartment, soft daylight, close-up",
    # 지하실 피난처
    "a narrow stone cellar staircase going down into an old Paris building basement, warm light from a bulb below",
    "a small hidden basement room with stone walls, an old armchair, a candle in a brass candlestick and a faded rug, warm light",
    "a single burning candle on a small wooden table in a stone cellar, warm light, close-up",
    f"{ROSA} sitting peacefully in an old armchair in a candle-lit stone cellar, eyes closed, faint smile, warm light",
    f"{MOMO} sitting on the floor of a candle-lit stone cellar beside an old armchair, looking at the candle, warm light",
    # 화장·향수
    "a small glass perfume bottle with a rubber bulb atomizer on a wooden shelf, warm candle light, close-up",
    "a scattered set of old makeup pots and a powder puff on a wooden table, warm candle light, close-up",
    "several melted candle stubs on a stone floor of a cellar, warm light, close-up",
    # 끝·남은 생
    f"{MOMO} standing at the top of a stone cellar staircase, light from the doorway on his face, medium shot",
    "an empty narrow wooden staircase in an old Paris building lit by morning sunlight, quiet",
    f"{MOMO} walking alone up a narrow cobblestone street at dawn, seen from behind, soft pink light",
    "pale pink dawn sky over the zinc rooftops and chimneys of Belleville Paris, wide shot",
    "pigeons flying over grey Paris rooftops in soft morning light, wide shot",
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
            seed = int(os.environ.get("SEED_BASE", "99600")) + i * 100 + k * 7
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
