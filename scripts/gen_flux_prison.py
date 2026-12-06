#!/usr/bin/env python3
"""「감옥으로부터의 사색」(신영복) Flux 무드 이미지 배치 생성

1969~1988 한국의 교도소 → 수번표·현판·책 글자를 피해 빛·창살·자연·손·얼굴 클로즈업 위주:
남한산성 성곽·겨울 → 독방의 햇살 한 줌 → 엽서 한 장(빈 면) → 대전 감방의 겨울 체온·여름 더위 →
함께 맞는 비 → 감옥 마당의 풀꽃·제비·나이테 → 창문과 문 → 늙은 아버지의 면회 → 전주 완산칠봉 →
출소·걷는 길.
⚠️ 수의에 수번표(숫자)가 붙는다 → 「plain unmarked grey uniform with no patches」. 글씨·붓글씨·책은 쓰지 않는다
([[project_flux_text_problem]]). 인물마다 「Korean … black hair」 명시.

    SEED_BASE=92000 .venv/bin/python scripts/gen_flux_prison.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Reflections_from_Prison_flux"))   # 검수 후 옮긴다

BASE = ("35mm period film still, South Korea in the 1970s, quiet contemplative atmosphere, soft natural daylight, "
        "shallow depth of field, bright enough to see clearly, not dark, muted grey, ochre and green tones, "
        "light film grain, no logos, no text, no letters, no numbers, no writing anywhere, no watermark, no signature")

SHIN = ("a thin Korean man in his thirties with short black hair cropped close and round gentle eyes, wearing a "
        "plain unmarked grey cotton prison uniform with no patches")
INMATES = ("several Korean men with close-cropped black hair in plain unmarked grey cotton prison uniforms with "
           "no patches")
FATHER = "a dignified elderly Korean man in his seventies with thin white hair, wearing a plain dark hanbok coat"

SCENES = [
    # 남한산성
    "ancient grey stone fortress walls winding along a snowy mountain ridge at dawn, pine trees, wide shot",
    f"{SHIN} sitting alone on the floor of a small bare cell, a single beam of winter sunlight falling on his hands",
    f"close-up of {SHIN} breathing warm breath into his cupped hands in a cold cell, frost on the small window",
    "a small barred window high in a bare plaster wall, pale winter sky and a bare tree branch outside",
    # 독방
    "a square patch of sunlight on a worn wooden floor of an empty cell, dust floating in the light",
    f"{SHIN} looking up at a small barred window with quiet eyes, soft light on his face, close-up portrait",
    "close-up of a plain blank cream-colored postcard lying on a worn wooden floor beside a short pencil, nothing written on it",
    f"close-up of the hands of {SHIN} holding a plain blank postcard, soft window light",
    # 한 포기 풀
    "a tiny wild dandelion growing from a crack at the foot of a tall grey concrete wall, sunlight, macro shot",
    "small wild violets and green weeds growing along the base of an old brick prison wall in spring",
    f"{SHIN} crouching in a dusty prison yard looking closely at a small green weed sprout, gentle smile",
    "a pair of swallows flying over a high grey wall into a clear spring sky",
    # 겨울 감방
    f"{INMATES} sleeping side by side under thin grey blankets on the floor of a crowded cell in winter, soft morning light",
    f"{INMATES} sitting close together on the floor of a cell sharing a small warm meal from tin bowls, quiet warmth",
    "snow falling softly on the roof tiles and grey walls of an old prison compound, quiet winter afternoon",
    f"{SHIN} and an older Korean inmate with grey stubble talking quietly while sitting against a cell wall, warm light",
    # 여름 징역
    f"{INMATES} lying close together sweating in a hot cramped cell on a summer afternoon, harsh light through bars",
    "close-up of a beaded sweaty forehead of a Korean man with close-cropped hair, summer heat, shallow depth of field",
    "a cracked dry prison yard under a blazing summer sun, heat haze above the ground, high grey wall",
    f"{SHIN} sitting alone by a barred window at night in summer, a faint cool breeze, moonlight on his face",
    # 함께 맞는 비
    "two Korean men in plain grey clothes walking side by side in the rain without umbrellas, seen from behind, soft grey light",
    "close-up of raindrops falling into puddles on a dirt yard, soft grey daylight",
    "a closed black umbrella leaning against a grey wall in the rain, wet ground",
    f"{SHIN} standing in a light rain in a prison yard with his face turned up to the sky, eyes closed, peaceful",
    # 나이테
    "close-up of the cross-section of a cut tree trunk showing many tight growth rings, warm natural light",
    "a lone tree standing in deep snow on a hillside, bare branches, bright overcast winter light",
    "close-up of new green buds on a bare winter branch with melting snow drops, macro",
    f"{SHIN} placing his palm on the rough bark of an old tree in a prison yard, close-up of the hand",
    # 창문과 문
    "an old wooden window with iron bars, warm sunlight streaming through onto a bare floor, still life",
    "a heavy old iron door slightly open with bright light coming through the gap, plain grey corridor",
    f"{SHIN} standing at an open doorway looking out into bright light, silhouette, seen from behind",
    "a long empty prison corridor with plain grey walls and soft light at the end",
    # 사람들에게서 배우다
    f"close-up of the rough calloused hands of an old Korean inmate carving a small piece of wood",
    f"{INMATES} working together in a prison carpentry workshop, sawdust floating in sunlight",
    f"{SHIN} laughing quietly with a young Korean inmate as they sit on a wooden bench, warm afternoon light",
    "a small sparrow perched on the iron bars of a window, soft morning light, close-up",
    # 가족
    f"{FATHER} sitting alone on a wooden bench in a plain visiting room, hands folded, patient expression",
    f"{FATHER} and {SHIN} facing each other across a plain wooden table, quiet emotional moment, soft light",
    "a Korean woman in her forties with black hair tied back, in a plain cardigan, reading a postcard by a window at home, back of the card toward camera blank",
    "an old traditional Korean house with a tiled roof and a small courtyard in autumn, persimmon tree",
    # 전주
    "gentle green mountains with seven low peaks under a soft blue sky, rural Korea, wide shot",
    f"{SHIN} looking at distant green mountains through a barred window, quiet longing, side profile",
    "a lone wild rabbit sitting in a grassy field at dawn, soft mist",
    "autumn leaves drifting down onto the ground beside a grey wall, warm light",
    # 출소와 걷기
    "a Korean man in his late forties with short black hair in a plain white shirt walking out through a large open iron gate into summer sunlight, seen from behind",
    "a dirt country road lined with poplar trees stretching into the distance on a bright summer day",
    "a Korean man in his late forties with short black hair in a plain white shirt walking alone along a country road through green rice fields, seen from behind",
    "a dense green forest of many trees standing together, sunlight through the canopy, wide shot",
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
