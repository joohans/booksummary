#!/usr/bin/env python3
"""「떨림과 울림」(김상욱) Flux 무드 이미지 배치 생성

물리 교양 에세이 → 사람·간판 대신 자연·빛·진동 사진 위주: 빛과 우주(성운·별·새벽빛) → 원자·별의 재료(먼지·불꽃) →
최소작용(던진 공·빛의 굴절) → 카오스(나비·물보라) → 엔트로피(녹는 얼음·흩어지는 잉크) → 양자(이중 슬릿 빛무늬) →
중력·전자기(사과·달·번개·자석 쇳가루) → 창발(새 떼·물고기 떼) → 진동(기타 줄·소리굽쇠·물결·클라드니 모래무늬) → 인간.
⚠️ 칠판·수식·책·시계는 글자가 붙는다 → 쓰지 않는다. 밤하늘은 어둡다 → 새벽·해 질 녘·밝은 성운으로 ([[project_flux_text_problem]]).

    SEED_BASE=89000 .venv/bin/python scripts/gen_flux_vibration.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Vibration_and_Resonance_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, quiet contemplative atmosphere, soft natural light, shallow depth of field, "
        "bright enough to see clearly, not dark, light film grain, gentle colors, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no watermark, no signature")

MAN = "a thoughtful Korean man in his fifties with short black hair and round glasses, wearing a plain navy sweater"
WOMAN = "a Korean woman in her thirties with shoulder-length black hair, wearing a plain cream knit sweater"
CHILD = "a Korean girl of about eight with black hair in a plain yellow raincoat"

SCENES = [
    # 빛과 우주
    "a bright colorful nebula of glowing pink and blue gas clouds with scattered stars, luminous, wide shot",
    "the first golden light of dawn spreading over a calm sea horizon, soft glow, wide shot",
    "a beam of sunlight passing through a glass prism and splitting into a rainbow spectrum on a plain white wall, close-up",
    "sunlight streaming through tall forest trees in visible rays, morning mist",
    "a spiral galaxy glowing brightly in deep space, luminous core, wide shot",
    f"{MAN} standing on a hill at bright twilight looking up at the first stars, the sky still blue, wide shot",
    # 원자·별·죽음
    "glowing golden dust particles floating in a sunbeam in a quiet empty room, close-up",
    "a bright shooting star streak over a mountain ridge at blue dusk, sky still bright",
    "dandelion seeds scattering in the wind against a bright blue sky, close-up",
    "fallen autumn leaves slowly decomposing on moist forest soil with tiny green sprouts, close-up",
    "sparks rising from a campfire into blue evening sky, warm light, close-up",
    f"{WOMAN} holding a handful of fine white sand letting it slip through her fingers on a beach, close-up",
    # 최소작용·카오스
    "a ball flying through the air in a perfect arc over a green field, motion, wide shot",
    "a straw in a glass of water appearing bent by refraction, bright window light, close-up",
    "a lifeguard running along a sandy beach toward the water at an angle, bright day, wide shot",
    "a blue butterfly with open wings resting on a flower, macro, soft background",
    "a waterfall crashing into turbulent white water and spray, sunlight, close-up",
    "swirling smoke from an incense stick forming chaotic curls against a plain light background, close-up",
    "storm clouds swirling over a wheat field, dramatic but bright light, wide shot",
    # 엔트로피·시간
    "an ice cube melting into a puddle on a plain wooden table, warm light, close-up",
    "a drop of blue ink spreading in a clear glass of water, swirling, close-up",
    "a broken teacup on a stone floor, pieces scattered, soft light, close-up",
    "an old abandoned wooden boat overgrown with grass on a riverbank, soft light, wide shot",
    f"{CHILD} jumping into a puddle with splashes, bright overcast day",
    # 양자·빛의 이중성
    "a pattern of bright and dark interference bands of laser light projected on a plain wall, close-up",
    "concentric ripples overlapping from two raindrops on a calm pond surface, close-up, soft light",
    "sunlight sparkling on ocean waves, bokeh, close-up",
    "a soap bubble floating in the air with iridescent rainbow colors, close-up",
    # 힘과 관계
    "a red apple falling from a tree branch, frozen in mid-air, orchard, soft light",
    "a full moon rising over the ocean at bright blue dusk with its reflection on the waves",
    "a lightning bolt striking over a distant plain under a bright stormy sky, wide shot",
    "iron filings forming curved field lines around a magnet on plain white paper, close-up",
    "two raindrops merging on a green leaf, macro",
    "two hands almost touching against a bright window light, close-up",
    # 창발
    "a huge murmuration of starlings forming a swirling shape in a pale evening sky, wide shot",
    "a school of silver fish swirling together underwater, sun rays from above",
    "a snowflake crystal in macro detail on dark wool, bright light",
    "a busy pedestrian crosswalk seen from high above, many people walking in patterns, no signs",
    # 진동·울림
    "close-up of a vibrating acoustic guitar string blurred with motion, warm light, shallow depth of field",
    "a metal tuning fork vibrating beside a glass of water with tiny ripples, close-up",
    "fine sand forming a symmetric geometric pattern on a vibrating metal plate, top view, close-up",
    "a large bronze temple bell hanging in an open wooden pavilion in the mountains, soft morning light, no signs",
    "a pendulum swinging in a bright empty room, motion blur, simple",
    "close-up of a child's swing moving through the air in a park, golden light",
    # 인간
    f"{MAN} sitting by a window in a quiet room, looking out thoughtfully, soft daylight, bare walls",
    f"{WOMAN} and {CHILD} lying on grass watching clouds, bright summer day, wide shot",
    f"{MAN} walking alone along a seashore at sunset, waves washing in, wide shot",
    "a small figure of a person standing on a cliff under a vast bright sky full of clouds, wide shot",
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
