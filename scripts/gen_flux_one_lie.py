#!/usr/bin/env python3
"""「이중 하나는 거짓말」(김애란) Flux 무드 이미지 배치 생성
고2 겨울방학, 비밀을 가진 세 아이. 인형 스톱모션풍. 인물은 옷 색으로 구분: 지우=회색 패딩, 소리=겨자색 카디건, 채운=남색 체육복, 선호=갈색 작업복.
⛔ 벽 글씨·표지판·지도·시계 금지(깨진 글자). 검수: 축소 시트(글자) → scripts/anatomy_sheet.py(인체).
    SEED_BASE=106000 .venv/bin/python scripts/gen_flux_one_lie.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/One_of_Them_Is_a_Lie_flux"))   # 검수 후 옮긴다

BASE = ("handcrafted stop-motion miniature film still, soft winter light, bright and clear, shallow depth of field, "
        "tender quiet mood, natural textures, smooth plain surfaces, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no watermark, no signature")
JIU = "a slim Korean teenage boy puppet with black hair, wearing a grey padded winter jacket"
SORI = "a Korean teenage girl puppet with a short black bob haircut, wearing a mustard yellow cardigan"
CHAE = "a tall Korean teenage boy puppet with very short black hair, wearing a navy blue tracksuit jacket"
SEON = "a middle-aged Korean man puppet with short black hair and a tired kind face, wearing a brown work jacket"
LIZ = "a small dark brown lizard with spiky scales and an orange ring around each eye"
DOG = "a golden retriever dog"

SCENES = [
    # 교실 · 자기소개 게임
    "an empty classroom with wooden desks and chairs, winter sunlight through the windows, bare plain walls, no people",
    f"{CHAE} standing in front of a bare plain wall, nervous face, head and shoulders",
    f"{SORI} sitting at a wooden desk by a bright window, looking away, medium shot",
    f"{JIU} sitting alone at a wooden desk by a bright window, looking down, medium shot",
    "three empty wooden chairs side by side in soft window light, no people",
    # 지우와 용식
    f"{JIU} sitting on the floor of a small dim room, knees up, lonely face, medium shot",
    f"{LIZ}, resting on a piece of driftwood, extreme close-up",
    f"{LIZ}, inside a glass terrarium with moss and a warm lamp, close-up",
    f"{JIU} smiling gently at a glass terrarium with a small dark lizard inside, side view, head and shoulders",
    "a small bunch of white chrysanthemums on a dark wooden table, soft light, close-up",
    "a grey winter sea with an empty concrete breakwater, pale sky, no people",
    f"{SEON} standing alone in a small kitchen doorway, head and shoulders, warm lamp light",
    # 떠나는 지우 · 공사장
    f"{JIU} walking away with a backpack along a snowy empty path, seen from behind, wide shot",
    "a construction site in winter, bare steel frames and stacked bricks under a pale sky, no people",
    f"{JIU} wearing a plain yellow safety helmet, tired face, bare concrete wall behind, head and shoulders",
    "a plain yellow safety helmet and dusty work gloves on a stack of bricks, close-up",
    # 소리의 손
    f"{SORI} holding a glass terrarium with a small dark lizard, medium shot, warm room",
    f"{SORI} looking worried, eyes wet, head and shoulders, bare pale wall behind",
    "a cluster of colored pencils in a plain glass jar, soft window light, close-up",
    f"{SORI} drawing at a wooden desk under a warm lamp, seen from behind, medium shot",
    f"{SORI} kneeling beside {DOG} on a bare school playground, winter light, medium shot",
    "a frosted window with soft blurred light, close-up, no people",
    # 채운 · 뭉치 · 그날 밤
    f"{CHAE} hugging {DOG}, warm light, medium shot",
    f"{DOG} lying on a blanket by a window, calm eyes, close-up",
    f"{CHAE} standing alone in a dim blue apartment stairwell, worried face, head and shoulders",
    "a quiet low apartment building at night with one lit window, deep blue sky, no people",
    "a slightly open door with warm light spilling into a dark hallway, no people",
    "an old soccer ball on a bare concrete floor, soft light, close-up",
    # 병원
    "an empty hospital bed with white sheets beside a bright window, no people",
    f"{SORI} and {CHAE} walking side by side in a long bright empty hospital corridor, seen from behind, wide shot",
    f"{SORI} and {CHAE} sitting apart on a plain bench in a bright corridor, medium shot",
    f"{SORI} looking down with a sad gentle smile, head and shoulders, bright window behind",
    # 만화
    f"{JIU} drawing on a tablet in a dark room, face lit by soft light, screen not visible, medium shot",
    f"{CHAE} sitting on a bed looking at a phone, face lit by soft light, screen not visible, medium shot",
    f"{CHAE} crying with closed eyes, head and shoulders, soft blue light",
    "a soft grey eraser and a pencil on blank white paper, close-up",
    # 용식의 죽음 · 묘지
    "an empty glass terrarium with moss and a small piece of driftwood, pale light, no people",
    f"{JIU} running along a snowy road at dusk, side view, medium shot",
    f"{SORI} standing on a snowy hill with bare trees in noon sunlight, seen from behind, wide shot",
    # 파출소 · 트럭
    f"{JIU} sitting alone on a plain bench against a bare wall, head down, medium shot",
    f"{SEON} opening a door with worried eyes, snow falling outside, medium shot",
    f"{SEON} and {JIU} sitting side by side inside a small truck, seen from the front through the windshield, snow falling",
    "snowflakes melting on a car window, soft evening light, extreme close-up, no people",
    "a small old blue truck driving along a snowy country road, soft evening light, wide shot, no people",
    # 연결
    f"{JIU}, {SORI} and {CHAE} standing side by side in falling snow, smiling softly, medium shot",
    "three sets of footprints in fresh snow leading toward a bright horizon, no people",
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
            seed = int(os.environ.get("SEED_BASE", "106000")) + i * 100 + k * 7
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
