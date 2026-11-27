#!/usr/bin/env python3
"""「열두 발자국」(정재승) Flux 무드 이미지 배치 생성

뇌과학 강연록 — 제목의 은유(인간이라는 숲으로 난 발자국) → 선택과 결정장애(갈림길·진열대 앞의 망설임)
→ 후회·결핍·놀이 → 새로고침(새벽·새 출발) → 미신(검은 고양이·네잎클로버) → 창의성(작업실)
→ 인공지능(로봇 손) → 혁명·순응하지 않는 사람(물살을 거스르는 물고기) → 칼 세이건과 우주.
글자 차단은 소재 선택으로 한다 ([[project_flux_text_problem]]) — 책·화면·포스트잇·간판·라벨 붙은 병은 쓰지 않는다.
잼병은 「plain unlabeled glass jars」, 인물은 장면마다 「Korean … black hair」 명시(서양인 방지).
BASE 는 사진풍 「35mm film still」(서명 0), 밤 장면은 쓰지 않는다(밝기).

    SEED_BASE=83000 .venv/bin/python scripts/gen_flux_twelvefootsteps.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Twelve_Footsteps_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, contemporary, natural daylight, "
        "bright enough to see clearly, not dark, light film grain, "
        "no logos, no text, no letters, no signs, no writing anywhere, no watermark, no signature")

WOMAN = "a Korean woman in her late twenties with shoulder-length black hair, wearing a cream knit sweater"
MAN = "a Korean man in his thirties with short black hair, wearing a navy cardigan over a white shirt"
CHILD = "a Korean child of six with short black hair, wearing a yellow t-shirt"

SCENES = [
    # 숲과 발자국
    "footprints on a narrow dirt path leading into a sunlit green forest, low angle, shallow depth of field",
    "a vast misty old-growth forest with sunbeams through tall trees, wide shot, morning light",
    f"{WOMAN} walking alone into a bright forest path, seen from behind, wide shot, morning light",
    "a forked path in a sunlit autumn forest splitting in two directions, wide shot",
    f"{MAN} standing at a fork in a forest path looking uncertain, wide shot, soft daylight",
    "macro photograph of glowing branching tree roots in moss looking like neurons, shallow depth of field, soft daylight",
    "a plastic anatomical model of a human brain on a plain wooden desk by a bright window, shallow depth of field",
    # 선택과 결정장애
    "a long wooden shelf crowded with many plain unlabeled glass jars of colourful fruit jam, shallow depth of field, soft daylight",
    "only six plain unlabeled glass jars of fruit jam on a small wooden table, shallow depth of field, soft daylight",
    f"{WOMAN} hesitating in front of a long shelf of unlabeled jam jars in a bright small shop, medium shot",
    f"close-up of a hand hovering between a red apple and a green apple on a wooden table, shallow depth of field, soft daylight",
    f"{MAN} sitting at a cafe table staring at two cups of coffee, thinking, medium shot, window light",
    f"{WOMAN} looking out of a bright window with a thoughtful expression, close-up, soft daylight",
    "a young runner falling on a track and getting back up, wide shot, bright daylight",
    # 후회와 결핍
    f"{MAN} sitting alone on a park bench looking back over his shoulder, wide shot, soft afternoon light",
    "a single empty bowl and a spoon on a plain table by a window, shallow depth of field, soft daylight",
    f"{WOMAN} drawing a map with a pencil on blank paper without any words, close-up of hands, shallow depth of field",
    # 놀이
    f"{CHILD} laughing and playing in a sandbox in a sunny park, medium shot",
    "Korean children running and playing tag on green grass in a sunny park, wide shot",
    f"{MAN} and {CHILD} building a sandcastle on a sunny beach, medium shot",
    "Korean adults laughing and playing frisbee in a sunny park, wide shot",
    f"{WOMAN} on a playground swing laughing, wide shot, bright afternoon light",
    # 새로고침
    "sunrise over a calm sea with a bright orange sky, wide shot",
    f"{WOMAN} standing on a hilltop watching the sunrise with arms open, seen from behind, wide shot",
    "running shoes laced up on a wooden floor beside a yoga mat, shallow depth of field, soft morning light",
    f"{MAN} jogging along a riverside path in the early morning, wide shot, bright morning light",
    # 미신
    "a black cat crossing a sunny cobblestone alley, low angle, shallow depth of field",
    "close-up of a four-leaf clover in green grass, shallow depth of field, soft daylight",
    "close-up of a hand tossing a coin into the air against a bright blue sky, shallow depth of field",
    "a broken mirror lying on a wooden floor reflecting sunlight, shallow depth of field",
    # 창의성
    f"{WOMAN} painting abstract colourful shapes on a large canvas in a bright messy art studio, medium shot",
    "a bright messy workshop table with wooden blocks, gears, string and tools, shallow depth of field, window light",
    f"{MAN} sketching shapes on a large sheet of blank paper on a wall, medium shot, bright daylight",
    "close-up of an old incandescent light bulb glowing on a bright white background",
    # 인공지능
    "a white humanoid robot hand and a human hand almost touching, close-up, bright white background",
    f"{WOMAN} facing a friendly white humanoid robot in a bright minimal room, medium shot",
    "a bright modern laboratory with white robotic arms, wide shot, clean daylight",
    # 혁명·순응하지 않는 사람
    "a single orange fish swimming against a school of grey fish in clear blue water, wide shot",
    f"{MAN} standing alone on a windy grassy hill facing the wind, coat blowing, wide shot, bright overcast",
    "a single bright red tulip standing taller than a field of white tulips, shallow depth of field, daylight",
    "a small green sprout growing through a crack in grey concrete, macro, shallow depth of field, daylight",
    # 칼 세이건과 우주
    "a white observatory dome on a mountain under a bright blue sky, wide shot",
    "a vivid colourful nebula in deep space, bright pink and blue clouds of gas and stars",
    f"{CHILD} looking up through a small telescope on a grassy hill at golden hour, wide shot",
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
            seed = int(os.environ.get("SEED_BASE", "83000")) + i * 100 + k * 7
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
