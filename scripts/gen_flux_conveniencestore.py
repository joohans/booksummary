#!/usr/bin/env python3
"""「편의점 인간」(무라타 사야카) Flux 무드 이미지 배치 생성

현대 도쿄의 편의점 — 새벽 개점 준비·계산대·인사하는 손 → 어린 시절(공원의 작은 새, 교실)
→ 혼자 사는 작은 방·도시락 → 가족·동창 모임의 질문 → 시라하(불평하는 남자)·좁은 방의 동거
→ 편의점을 떠난 뒤의 무력감(빈 방·멈춘 시계 없이) → 면접 가는 길 → 다시 편의점의 빛.
⚠️ 편의점은 상품 라벨·간판·가격표 글자 지옥이다 — 진열대는 「얕은 심도로 흐릿한 색 덩어리」로만,
   포장은 「plain unlabeled」, 간판·유리문 문구·계산대 화면·명찰·영수증은 쓰지 않는다 ([[project_flux_text_problem]]).
인물은 장면마다 「Japanese … black hair」 명시. BASE 는 사진풍 「35mm film still」(서명 0), 밤 장면 금지(밝기).

    SEED_BASE=85000 .venv/bin/python scripts/gen_flux_conveniencestore.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Convenience_Store_Woman_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, contemporary Japan, soft natural light, shallow depth of field, "
        "bright enough to see clearly, not dark, light film grain, "
        "no logos, no text, no letters, no signs, no writing anywhere, no watermark, no signature")

KEIKO = "a Japanese woman in her mid thirties with shoulder-length straight black hair, plain face, wearing a plain light blue store uniform shirt without any badge"
KEIKO_C = "a Japanese woman in her mid thirties with shoulder-length straight black hair, wearing a plain grey cardigan"
GIRL = "a Japanese girl of seven with short black bob hair, wearing a plain yellow dress"
SHIRAHA = "a thin tall Japanese man in his mid thirties with messy black hair and a sullen expression, wearing a wrinkled plain grey sweatshirt"
SISTER = "a Japanese woman in her early thirties with black hair in a low ponytail, wearing a plain beige sweater"
MOTHER = "a Japanese woman in her sixties with short grey-black hair, wearing a plain lavender blouse"
FRIENDS = "three Japanese women in their thirties with black hair, wearing plain pastel blouses"
SHELF = "softly blurred convenience store shelves in the background rendered as out-of-focus pastel color blocks"

SCENES = [
    # 편의점의 아침
    f"{KEIKO} standing behind a plain white counter at dawn, bowing politely, {SHELF}, medium shot",
    f"close-up of a Japanese woman's hands neatly lining up plain unlabeled white rice balls wrapped in clear film in a row, {SHELF}",
    f"{KEIKO} smiling a practiced smile in a bright clean store, {SHELF}, close-up portrait",
    "early morning city street in Tokyo with pale sky, a quiet sidewalk and young ginkgo trees, no shops, wide shot",
    f"{KEIKO} wiping a plain white counter with a cloth, morning light through a large window, {SHELF}",
    f"close-up of a Japanese woman's hands placing plain unlabeled glass bottles of water into a cooler, condensation, shallow depth of field",
    f"{KEIKO} standing very straight with hands folded in front, eyes closed as if listening, {SHELF}, medium shot",
    "close-up of a plain metal bell and morning light on a clean tiled floor, shallow depth of field",
    # 어린 시절
    f"{GIRL} crouching in a sunny park looking at a small dead bluebird lying on the grass, other children crying in the soft background",
    "a small blue bird lying gently on green grass with fallen petals, soft sunlight, close-up",
    f"{GIRL} sitting alone at a wooden school desk by a window in an empty classroom, soft afternoon light",
    f"{GIRL} standing quietly beside {MOTHER} who looks worried, inside a plain living room with bare walls",
    f"{GIRL} watching other children playing in a schoolyard from the shade of a tree, wide shot",
    # 혼자의 방
    f"{KEIKO_C} eating plain white rice and boiled vegetables alone at a small low table in a tiny tidy apartment with bare walls",
    "a tiny neat Japanese apartment room with a folded futon, bare white walls and a small window with sheer curtain, morning light",
    f"{KEIKO_C} lying on a futon with eyes open, listening, morning light on the ceiling",
    f"{KEIKO_C} walking alone along a quiet residential street with low houses and potted plants, morning, wide shot",
    f"{KEIKO_C} looking at her reflection in a small round mirror with no expression, bare wall behind",
    # 질문하는 사람들
    f"{FRIENDS} and {KEIKO_C} sitting around a cafe table with teacups, the friends leaning in curiously, soft daylight, bare walls",
    f"{KEIKO_C} sitting stiffly at a family dinner table with {MOTHER} and {SISTER}, plain dishes, bare walls, warm daylight",
    f"{SISTER} holding a baby wrapped in a plain white blanket, smiling softly, plain living room",
    f"close-up of {KEIKO_C} holding a teacup, polite blank smile, friends blurred in the background",
    f"{SISTER} crying quietly at a kitchen table while {KEIKO_C} watches with a puzzled face, daylight",
    # 시라하
    f"{SHIRAHA} slouching against a plain wall with arms crossed, scowling, {SHELF}",
    f"{SHIRAHA} talking angrily with a raised hand at a small table in a plain cafe with bare walls, daylight",
    f"{KEIKO_C} and {SHIRAHA} sitting across from each other at a plain table in a family restaurant with bare walls, awkward silence",
    f"{SHIRAHA} sitting inside an empty bathtub with a blanket in a small plain white bathroom, eating from a plain bowl",
    f"{KEIKO_C} placing a plain bowl of boiled vegetables on a low table in a cramped apartment, {SHIRAHA} sulking in the background",
    f"close-up of two plain toothbrushes in a glass by a small white sink, morning light",
    f"{SHIRAHA} lying on a futon staring at the ceiling, crumpled blanket, dim but visible daylight",
    f"{KEIKO_C} standing at an apartment door in morning light while {SHIRAHA} looks on with suspicion",
    # 떠난 뒤
    f"{KEIKO_C} sitting on the floor of a bare room in pyjamas at noon, unfocused gaze, daylight through curtains",
    "a messy low table with a half-eaten plain bowl of noodles and scattered plain cups, daylight, close-up",
    f"{KEIKO_C} standing on a pedestrian bridge looking down at a quiet street, overcast sky, wide shot",
    f"close-up of a Japanese woman's hand resting still on her knee, daylight, plain grey skirt",
    # 면접 가는 길
    f"{KEIKO_C} wearing a plain black suit walking beside {SHIRAHA} in a grey jacket along a sunny sidewalk lined with trees, wide shot",
    f"{KEIKO_C} in a plain black suit stopping suddenly on a sidewalk, turning her head toward the bright window of a shop, sunlight",
    f"{KEIKO_C} in a plain black suit straightening blurred colorful shelves with quick precise hands, bright store light, shallow depth of field",
    f"{KEIKO_C} in a plain black suit with eyes shining, standing in a bright store, {SHELF}, close-up",
    f"{SHIRAHA} in a grey jacket shouting with an angry face on a sunny sidewalk, trees behind, medium shot",
    f"{KEIKO_C} in a plain black suit walking away alone along a bright sidewalk with a calm smile, back view, wide shot",
    # 다시 빛
    f"{KEIKO} pressing her palm against a large clear glass window, morning light flooding in, reflection of sky",
    f"{KEIKO} bowing deeply in a bright clean store with warm morning light, {SHELF}, wide shot",
    "a bright convenience store interior at dawn seen through a clear glass door, shelves rendered as soft blurred pastel colors, no signs, no people",
]

# 2차(SEED 86000, FLUX_OUT=..._flux2): 1차 88장 중 40장이 진열대 라벨·간판·표지판 글자로 폐기됐다.
# 「convenience store」·진열대·거리를 빼고 유니폼·흰 계산대·맨벽·창빛·손 클로즈업으로 편의점을 암시한다.
WALL = "against a plain white wall, bright even fluorescent light, nothing else in the background"
SCENES2 = [
    f"{KEIKO} standing behind a plain white counter {WALL}, bowing politely, medium shot",
    f"{KEIKO} smiling a practiced polite smile {WALL}, close-up portrait",
    f"close-up of a Japanese woman's hands in light blue sleeves arranging plain white rice balls wrapped in clear film on a white tray, plain white background",
    f"close-up of a Japanese woman's hands holding out coins on an open palm over a plain white counter, plain white background",
    f"{KEIKO} wiping a plain white counter with a cloth {WALL}",
    f"{KEIKO} standing very straight with hands folded in front, eyes closed as if listening {WALL}, medium shot",
    f"{KEIKO} mopping a clean white tiled floor at dawn, plain white walls, empty room, wide shot",
    f"{KEIKO} looking out through a large clear window at a pale dawn sky, reflection of her face in the glass, close-up",
    f"close-up of a stack of plain white paper cups and a steaming kettle on a white counter, plain white background",
    f"{KEIKO} and a Japanese woman in her fifties with short black hair in the same plain light blue uniform shirt laughing together {WALL}",
    f"{KEIKO_C} wearing a plain black suit standing straight with eyes shining {WALL}, close-up portrait",
    f"{KEIKO_C} wearing a plain black suit arranging plain white boxes neatly on a white table with quick precise hands {WALL}",
    f"{KEIKO_C} wearing a plain black suit walking alone along a park path lined with ginkgo trees, calm smile, back view, wide shot",
    f"{SHIRAHA} in a grey jacket shouting angrily in a quiet park with trees, medium shot",
    f"{KEIKO_C} standing on a pedestrian bridge over a river looking down, overcast sky, wide shot",
    f"{KEIKO} bowing deeply {WALL}, warm morning light from the side, wide shot",
    f"close-up of a Japanese woman's face in profile, eyes closed, listening, soft white light, plain white background",
    f"{KEIKO} pressing her palm against a large clear glass window with only pale blue sky beyond, morning light",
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
            seed = int(os.environ.get("SEED_BASE", "85000")) + i * 100 + k * 7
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
