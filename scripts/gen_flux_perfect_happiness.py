#!/usr/bin/env python3
"""「완전한 행복」(정유정) Flux 무드 이미지 배치 생성
외딴 시골집과 반달늪의 오리 → 유나(뒷모습·손) → 은호의 불안 → 딸 지유의 비밀 → 언니 재인의 추적
→ 섬·제주풍 바다와 안개 → 「행복은 뺄셈」 은유(지워지는 것들) → 남는 고요.
⚠️ 현대 한국 장면은 간판·라벨이 붙는다 → 시골·자연·실내 맨벽·손 클로즈업, 인물마다 「Korean … black hair」
([[project_flux_text_problem]]). 사진풍 35mm BASE(모서리 서명 0). 스릴러지만 밝기 ≥60 유지(낮 그늘·안개).
실제 사건 모티프·폭력 장면은 그리지 않는다.
    SEED_BASE=98000 .venv/bin/python scripts/gen_flux_perfect_happiness.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Perfect_Happiness_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, soft natural daylight, shallow depth of field, "
        "bright enough to see clearly, not dark, muted cool tones with gentle warmth, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no signs, no watermark, no signature")
YUNA = "a beautiful Korean woman in her late thirties with long straight black hair, wearing a plain cream knit cardigan"
GIRL = "a seven-year-old Korean girl with black bobbed hair, wearing a plain pale yellow dress"
EUNHO = "a gentle Korean man in his early forties with short black hair, wearing a plain navy sweater"
JAEIN = "a Korean woman in her early forties with shoulder-length black hair and a serious face, wearing a plain grey trench coat"

SCENES = [
    # 외딴 시골집과 늪
    "an isolated old Korean country house with a tiled roof at the end of an empty dirt road, surrounded by reeds and hills, overcast morning, wide shot",
    "a crescent-shaped marsh pond surrounded by tall reeds in the Korean countryside, mist on the water, soft morning light, wide shot",
    "a flock of mallard ducks swimming on a still marsh pond, ripples, reeds, soft light",
    f"{YUNA} seen from behind, standing at the edge of a misty marsh pond scattering feed to ducks, calm and graceful",
    "close-up of a woman's hands mixing grain duck feed in a plain metal bowl on a wooden porch, soft daylight",
    "an empty country road with no bus stop winding between bare hills, grey sky, lonely atmosphere",
    "an old wooden gate half open to an overgrown country yard, wild grass, quiet afternoon",
    "a rusty water pump and a stone well in an abandoned country yard, autumn leaves, soft light",
    # 유나 — 완벽한 행복
    f"{YUNA} smiling serenely in a bright minimalist living room with plain white walls, perfectly arranged, slightly unsettling calm",
    f"close-up portrait of {YUNA}, faint smile, cool eyes looking slightly away, soft window light",
    "a perfectly set dining table with white plates and a single white flower in a glass vase, plain white wall, immaculate",
    "close-up of a woman's elegant hand straightening a fork on a perfectly arranged table",
    f"{YUNA} brushing a little girl's black hair in front of a plain wooden dresser, tender but controlled, soft light",
    "a blank wooden picture frame lying face down on a polished table, shallow depth of field",
    "a single red apple on a white table with one slice cut away, minimal still life, soft daylight",
    # 은호
    f"{EUNHO} standing at a window of a quiet apartment at dusk, uneasy expression, plain walls, soft lamplight",
    f"{EUNHO} and {YUNA} sitting on a park bench talking, autumn trees, she speaks calmly while he listens uncertainly",
    f"{EUNHO} driving alone on a misty country road, worried face, seen through the windshield",
    f"{EUNHO} sitting on the edge of a bed in the dim morning, head in his hands, plain room",
    "a man's hand hesitating over a closed wooden door handle in a quiet hallway, plain wall",
    # 지유
    f"{GIRL} sitting alone on a wooden porch of a country house hugging her knees, looking at the marsh",
    f"{GIRL} holding her finger to her lips as if keeping a secret, soft light, plain background",
    f"{GIRL} peeking through a gap in a sliding paper door, curious and frightened, soft light",
    f"{GIRL} asleep in a small bed with a worried expression, moonlight-like soft blue light, bright enough to see",
    f"{GIRL} kneeling by a marsh pond feeding a small duckling from her hand, gentle",
    f"{GIRL} drawing with crayons on plain blank paper at a low table, only shapes and colors, no letters",
    "a small girl's red rain boots standing alone on a muddy path by reeds",
    # 재인
    f"{JAEIN} walking briskly along a rainy city street holding a plain black umbrella, determined, blurred background",
    f"{JAEIN} sitting at a plain wooden desk at night looking at old blank photographs, desk lamp, thoughtful",
    f"{JAEIN} standing at the edge of the marsh pond looking toward the country house, wind in her hair, overcast",
    f"two Korean sisters as young girls in 1990s clothes sitting apart on a sofa, the older one tense, the younger one smiling sweetly",
    f"{JAEIN} holding the hand of a seven-year-old Korean girl with black bobbed hair, protective, walking along a country path",
    f"{JAEIN} driving a car on a winding mountain road at dusk, headlights on, determined expression",
    # 계절·안개·물 — 긴장
    "thick fog rolling over a reed marsh at dawn, ghostly but bright, wide shot",
    "dark still water of a marsh reflecting grey clouds, a single duck feather floating, close-up",
    "tall reeds bending in strong wind beside a pond, dramatic moving clouds, daylight",
    "rain falling on a still pond, concentric ripples, soft grey light",
    "an empty wooden rowboat tied at the edge of a misty marsh, quiet morning",
    "footprints in wet mud leading toward a marsh, reeds, overcast daylight",
    "a country house window at dusk with a single warm light glowing inside, surrounded by blue twilight, bright enough to see",
    # 뺄셈의 은유
    "a family of wooden dolls on a shelf where one doll has fallen over, soft light, plain wall",
    "an empty child's swing moving slightly in the wind under a tree in a country yard",
    "a dandelion seed head losing its seeds in the wind against a pale sky, close-up",
    "a white chalk drawing of a house on dark ground being washed away by rain, close-up, no letters",
    # 남는 고요
    "a calm marsh pond at sunrise with golden light on the reeds, ducks gliding, peaceful",
    "a little girl and a woman walking away together along a bright seaside path, seen from behind, hopeful morning",
    "sunlight breaking through clouds over quiet Korean countryside hills, wide shot, serene",
    "a single white duck swimming alone across a sunlit pond, gentle ripples, peaceful",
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
            seed = int(os.environ.get("SEED_BASE", "98000")) + i * 100 + k * 7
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
