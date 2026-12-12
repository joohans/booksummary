#!/usr/bin/env python3
"""「해가 지는 곳으로」(최진영) Flux 무드 이미지 배치 생성
바이러스 이후 텅 빈 세계 → 러시아 대륙(초원·자작나무숲·빈 도로·버려진 마을) → 도리와 미소 자매
→ 트럭으로 떠도는 지나 가족·지나와 도리 → 건지의 따뜻한 바다 꿈 → 류와 단 가족 → 해가 지는 서쪽 지평선.
⚠️ 러시아 거리·마을은 키릴 문자 간판이 붙는다 → 들판·숲·호숫가·실내 맨벽·손 클로즈업 위주, 트럭은 「no markings」.
인물마다 「Korean … black hair」([[project_flux_text_problem]]). 사진풍 35mm BASE. 폐허지만 밝기 ≥60 유지(흐린 낮·노을빛).
감염·시신·폭력 장면은 그리지 않는다.
    SEED_BASE=99000 .venv/bin/python scripts/gen_flux_warm_horizon.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/To_the_Warm_Horizon_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, soft natural daylight, shallow depth of field, "
        "bright enough to see clearly, not dark, muted earthy tones with gentle warmth, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no signs, no watermark, no signature")
DORI = "a Korean woman in her early twenties with short black hair and a determined face, wearing a plain khaki parka"
MISO = "a ten-year-old Korean girl with black hair in a plain red knit hat and a plain grey coat"
JINA = "a Korean woman in her early twenties with long black hair tied in a ponytail, bright eyes, wearing a plain faded denim jacket"
GUNJI = "a quiet Korean teenage boy of seventeen with messy black hair, wearing a plain grey hooded sweatshirt"
RYU = "a tired Korean woman in her early forties with black hair tied back, wearing a plain olive jacket"
DAN = "a Korean man in his mid forties with short black hair and stubble, wearing a plain dark brown jacket"
TRUCK = "a plain white box truck with no markings"

SCENES = [
    # 무너진 세계
    "an empty two-lane highway stretching across a vast flat grassland to the horizon, no cars, overcast bright sky, wide shot",
    "an abandoned car with open doors on the shoulder of an empty country road, tall grass, quiet, soft daylight",
    "a deserted wooden village of small log houses with blue window frames, no people, overgrown grass, overcast day",
    "an empty kitchen with plain walls, a cold kettle and an open empty cupboard, dust in the light, abandoned",
    "a field of tall wild grass swaying in the wind under a huge pale sky, lonely, wide shot",
    "a flock of crows flying over an empty brown field under a pale sky",
    "plain white face masks scattered on wet ground among fallen leaves, close-up, shallow depth of field",
    "a wooden fence and an open gate in front of an empty farmhouse, long grass, no people, soft daylight",
    # 도리와 미소
    f"{DORI} walking along an empty road across a vast grassland holding the hand of {MISO}, seen from behind, wide shot",
    f"{DORI} kneeling to tie the scarf of {MISO} on a windy plain, protective and tender",
    f"{MISO} looking up with clear silent eyes, close-up portrait, soft daylight, plain background",
    f"{DORI} and {MISO} resting under a birch tree, the girl asleep on her sister's lap, dappled light",
    f"{DORI} communicating with {MISO} using hand gestures, both smiling slightly, plain background, soft light",
    "close-up of an older sister's hand holding a small girl's hand in a red mitten, walking",
    f"{DORI} sharing a small piece of bread with {MISO} beside a campfire at dusk, warm firelight, bright enough to see",
    f"{DORI} carrying {MISO} on her back across a shallow stream in a birch forest",
    # 지나와 트럭
    f"{TRUCK} parked on a dirt track at the edge of a birch forest, morning mist, wide shot",
    f"{JINA} sitting on the roof of {TRUCK} looking at the horizon, wind in her hair, bright sky",
    f"{JINA} smiling and reaching out her hand from the back of {TRUCK}, warm afternoon light",
    f"{DORI} and {JINA} sitting side by side on a grassy hill, shoulders touching, looking at the sky, gentle",
    f"close-up of {JINA} and {DORI} looking at each other, tender silence, soft golden light",
    "two young women's hands intertwined resting on dry grass, close-up, soft light",
    f"{JINA} laughing with her eyes closed in a field of wildflowers, bright day",
    f"{DORI} and {JINA} wrapped in one blanket beside a small campfire at night, warm firelight, bright enough to see",
    # 건지
    f"{GUNJI} sitting alone at the back of {TRUCK}, hugging his knees, looking at the passing grassland",
    f"{GUNJI} standing on a rocky lakeshore staring at the wide water, wind, overcast bright day",
    f"{GUNJI} carefully giving {MISO} a smooth pebble, shy smile, soft light",
    "a dreamlike warm turquoise sea with a sunny sandy beach and palm trees, gentle waves, bright summer light",
    "a teenage boy's hands holding a simple handmade fishing line beside clear blue water, close-up",
    f"{GUNJI} asleep in the back of a truck, dreaming, soft warm light on his face",
    # 류와 단
    f"{RYU} and {DAN} walking with heavy backpacks along a railway track through a birch forest, seen from behind",
    f"{RYU} sitting by a window of an abandoned log house, holding a small child's knitted sweater, quiet grief, soft light",
    f"{RYU} and {DAN} talking face to face by a campfire, honest and emotional, warm firelight, bright enough to see",
    f"{DAN} holding the hand of {RYU} tightly on an empty road, wind, overcast",
    "a small pair of children's shoes left on a wooden windowsill, plain wall, soft light, close-up",
    f"{RYU} hugging {MISO} gently, a mother's warmth, soft daylight, plain background",
    # 대륙과 여정
    "a vast lake with pale blue water and distant mountains, rocky shore, no people, overcast bright sky, wide shot",
    "an endless birch forest with white trunks and golden leaves, soft daylight, no people",
    "an old railway bridge over a wide river in empty steppe, overcast, wide shot",
    "a lone figure walking toward distant hills across golden grassland, tiny in the frame, wide shot",
    "four travelers walking in a line along a ridge against a pale sky, silhouettes, wide shot",
    "a rusty empty train car standing in tall grass, birch trees behind, soft daylight",
    # 해가 지는 곳으로
    "a huge sunset over a flat grassland, golden and orange sky, a dirt road leading toward the setting sun, wide shot",
    f"{DORI}, {MISO} and {JINA} walking together toward the setting sun on a dirt road, seen from behind, golden light",
    "the sun setting into a wide lake, warm orange reflections on the water, calm",
    "wildflowers glowing in warm evening light at the edge of a field, shallow depth of field",
    "a first green spring sprout pushing through cracked dry earth, close-up, warm light",
    "a soft warm horizon at dusk with pink and gold clouds over an endless plain, peaceful, wide shot",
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
            seed = int(os.environ.get("SEED_BASE", "99000")) + i * 100 + k * 7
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
