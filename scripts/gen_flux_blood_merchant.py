#!/usr/bin/env python3
"""「허삼관 매혈기」(위화) Flux 무드 이미지 배치 생성
1950~60년대 중국 강남 소도시 — 비단실 공장 → 첫 매혈(우물·물 사발) → 승리반점(돼지간볶음·황주) → 허옥란·결혼
→ 일락이 → 흉년·국수 → 거리의 허옥란 → 상하이 가는 강길 → 노년.
⛔ 포스터·현수막·대자보·상점 정면 금지(한자가 붙는다). 군중 장면 금지(깃발).
인물마다 Chinese·얼굴 명시. 검수: 축소 시트(글자) → scripts/anatomy_sheet.py(인체).
    SEED_BASE=104000 .venv/bin/python scripts/gen_flux_blood_merchant.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Chronicle_of_a_Blood_Merchant_flux"))   # 검수 후 옮긴다

BASE = ("35mm period film still, small river town in eastern China, 1950s and 1960s, soft natural daylight, "
        "shallow depth of field, bright enough to see clearly, not dark, warm faded colors, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no watermark, no signature")
SAM = "a lean Chinese man in his thirties with short black hair and a plain honest face, wearing a faded blue cotton work jacket"
RAN = "a pretty Chinese woman in her late twenties with two black braids, wearing a floral cotton jacket"
ILLAK = "a thin Chinese boy of about ten with short black hair, wearing a patched grey cotton jacket"
OLD = "a gaunt Chinese man in his late forties with short greying black hair and tired eyes"
ELDER = "an elderly Chinese man of about sixty with short white hair and a wrinkled kind face, wearing a dark blue cotton jacket"

SCENES = [
    # 도시·공장
    "grey tiled rooftops of an old small Chinese river town in pale morning mist, wide shot",
    "a narrow stone-paved lane between whitewashed old Chinese houses, soft daylight, quiet, wide shot",
    "an old stone arch bridge over a calm canal in a small Chinese river town, soft daylight, wide shot",
    "heaps of white silkworm cocoons in large round woven bamboo trays, close-up, soft daylight",
    f"{SAM} pushing a wooden cart piled with white silkworm cocoons through an old silk mill, soft window light, medium shot",
    "strands of raw white silk hanging on wooden frames in an old silk mill, soft window light, no people",
    # 첫 매혈·물·시골
    "green watermelon field beside a dirt path in the Chinese countryside, summer daylight, wide shot",
    "an old stone well with a wooden bucket in a village courtyard, soft daylight, close-up",
    "a plain ceramic bowl filled with clear water on a rough wooden table, soft daylight, close-up",
    f"{SAM} walking along a dirt road between rice paddies with two young Chinese farmers, seen from behind, morning light, wide shot",
    "an empty hospital corridor with pale green walls and a wooden bench, 1950s, soft window light, no people",
    "a single glass bottle and coiled rubber tube on a white enamel tray, soft window light, close-up",
    # 승리반점
    "a white plate of stir-fried sliced pork liver with green scallions on a dark wooden table, steam rising, close-up",
    "a small ceramic wine pot warming in a bowl of hot water beside a small cup on a dark wooden table, close-up, warm light",
    f"{SAM} sitting alone at a wooden table by the window of an old small-town Chinese eatery, a plate of food before him, warm light, medium shot",
    # 허옥란·결혼
    f"{RAN} smiling behind a steaming wok of golden fried dough twists on a street in the morning, medium shot",
    "golden fried dough twists stacked in a bamboo basket, close-up, warm morning light",
    f"{SAM} and {RAN} walking side by side along a canal, spring daylight, medium shot",
    "a simple Chinese country bedroom with a wooden bed and a folded red cotton quilt, soft daylight, no people",
    # 세 아들·일락이
    "three young Chinese brothers with short black hair in patched cotton jackets sitting on a stone doorstep, soft daylight, medium shot",
    f"{ILLAK} standing alone in a stone lane looking down sadly, soft daylight, medium shot",
    f"{SAM} sitting on a bamboo chair in a small courtyard with a troubled frown, soft daylight, medium shot",
    f"{RAN} sitting on the stone threshold of an old house, crying, soft daylight, medium shot",
    "an almost empty old Chinese room with bare walls and one wooden stool, soft window light, no people",
    # 흉년·국수
    "a cracked dry field under a pale sky in the Chinese countryside, wide shot",
    "a thin watery corn porridge in a chipped bowl on a rough wooden table, close-up, soft daylight",
    f"{SAM} lying in bed beside his three small sons under one cotton quilt, all awake, soft lamplight, medium shot",
    "a single roasted sweet potato on a rough wooden table, steam rising, close-up, warm light",
    f"{ILLAK} walking alone down a long empty stone lane at dusk, seen from behind, soft blue light, wide shot",
    f"{SAM} carrying {ILLAK} on his back along a stone lane in the evening, warm light from a window ahead, medium shot",
    "a steaming bowl of plain noodles in broth on a dark wooden table, close-up, warm light",
    f"{ILLAK} smiling over a steaming bowl of noodles, warm light, close-up of the face",
    # 굴뚝·문혁
    "an old tiled roof with a brick chimney against a pale sky, small Chinese town, soft daylight",
    f"{RAN} standing on a small wooden stool alone in an empty stone street, head lowered, grey daylight, wide shot",
    f"{SAM} walking up to {RAN} in an empty street carrying a covered lunch bowl, grey daylight, medium shot",
    # 상하이 가는 길
    "a wide grey river in winter with low mist and bare trees on the bank, wide shot",
    "a wooden barge loaded with silkworm cocoons drifting on a calm wide river, winter daylight, wide shot",
    f"{OLD} in a padded cotton coat sitting on stone steps by a cold river, exhausted, winter daylight, medium shot",
    f"{OLD} in a padded cotton coat walking alone along a snowy river path, seen from behind, wide shot",
    "a quiet 1960s hospital ward with white iron beds and white sheets, soft window light, no people",
    f"{OLD} sitting beside a hospital bed where his grown Chinese son in his early twenties rests under a white blanket, soft window light, medium shot",
    # 노년
    f"{ELDER} walking slowly alone on an old stone-paved street, soft daylight, seen from behind, wide shot",
    f"{ELDER} standing in the middle of a stone street with tears on his cheeks, soft daylight, close-up of the face",
    f"{ELDER} and an elderly Chinese woman with short grey hair sitting together at a wooden table in a small eatery, smiling, plates of food before them, warm light, medium shot",
]
# 보충분: 1차에서 한자 간판·포스터·인체 이상으로 빠진 핵심 장면을 민무늬 벽·얕은 심도로 다시 그린다
WALL = "behind is only a bare smooth beige plaster wall with nothing on it"
SCENES2 = [
    f"{SAM} sitting at a wooden table, head and shoulders portrait, steam rising in front of him, {WALL}, warm light",
    f"{SAM} head and shoulders portrait, looking down thoughtfully, {WALL}, soft window light",
    f"{SAM} smiling gently, head and shoulders portrait, {WALL}, warm evening light",
    f"{SAM} walking alone on a dirt path between green rice paddies, seen from behind, only fields and sky, wide shot",
    f"{SAM} carrying a small Chinese boy piggyback on a dirt path through open fields at sunset, seen from behind, silhouettes, only fields and sky, wide shot",
    f"{ILLAK} head and shoulders portrait with sad eyes, {WALL}, soft daylight",
    f"{ILLAK} sitting alone on a grassy river bank looking at the water, seen from behind, only water and sky, wide shot",
    f"{ILLAK} smiling warmly, head and shoulders portrait, {WALL}, warm light",
    f"{RAN} head and shoulders portrait, looking down with tearful eyes, {WALL}, soft daylight",
    f"{RAN} smiling shyly, head and shoulders portrait, {WALL}, spring daylight",
    f"{OLD} head and shoulders portrait, pale and exhausted, wearing a plain padded grey cotton jacket, {WALL}, cold window light",
    f"{OLD} in a plain padded grey cotton jacket sitting in a small wooden boat on a wide misty river, seen from behind, only water and sky, wide shot",
    f"{ELDER} head and shoulders portrait, crying with tears on his cheeks, {WALL}, soft daylight",
    f"{ELDER} smiling with wet eyes, head and shoulders portrait, {WALL}, warm light",
    f"{ELDER} walking slowly alone on a path beside a calm river, seen from behind, only trees and water, wide shot",
    f"{ELDER} and an elderly Chinese woman with short grey hair and a dark cotton jacket, side by side, smiling, head and shoulders portrait, {WALL}, warm light",
    "a single white iron hospital bed with white sheets against a bare pale green wall, soft window light, no people",
    "three empty ceramic bowls and wooden chopsticks on a rough wooden table, soft window light, close-up",
    "three pairs of small worn cloth shoes in a row on a stone doorstep, soft daylight, close-up",
    "white silkworm cocoons spread on dry straw, extreme close-up, soft daylight",
    "a wooden boat moored on a misty canal beside willow trees, morning light, no buildings, wide shot",
    "a quiet frozen river bank with dry reeds in light snow, winter daylight, wide shot",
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
            seed = int(os.environ.get("SEED_BASE", "104000")) + i * 100 + k * 7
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
