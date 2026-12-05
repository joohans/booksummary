#!/usr/bin/env python3
"""「기사단장 죽이기」(무라카미 하루키) Flux 무드 이미지 배치 생성

2000년대 일본 오다와라 산속 → 간판·거리 없이 산·숲·아틀리에 실내·클로즈업 위주:
떠나는 화가(빗속 운전·바다) → 산속 집·아틀리에·이젤·물감 → 다락방 부엉이·감춰진 일본화 →
골짜기 건너 하얀 저택·멘시키 → 덤불숲 돌무덤·둥근 구덩이·방울 → 손바닥만 한 기사단장(이데아) →
소녀 마리에 초상화 → 요양원의 노화가 → 사라진 소녀 → 어두운 강·얼굴 없는 사공·좁은 동굴(메타포) →
구덩이 바닥 → 귀환·잠든 아이.
⚠️ 거리·차(번호판·상표)·책·시계는 글자가 붙는다 → 쓰지 않는다. 동굴·밤은 어둡다 → 등불·새벽빛으로 ([[project_flux_text_problem]]).

    SEED_BASE=91000 .venv/bin/python scripts/gen_flux_commendatore.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Killing_Commendatore_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, contemporary rural Japan in the mountains near the sea, quiet mysterious atmosphere, "
        "soft natural daylight, shallow depth of field, bright enough to see clearly, not dark, muted green and "
        "wood tones, light film grain, no logos, no text, no letters, no numbers, no writing anywhere, "
        "no watermark, no signature")

PAINTER = ("a Japanese man of about thirty-six with short black hair and light stubble, wearing a plain grey "
           "wool sweater")
MENSHIKI = ("an elegant Japanese man in his fifties with thick pure white hair neatly combed, clean-shaven, "
            "wearing a plain navy cardigan over a white shirt")
MARIYE = ("a quiet Japanese girl of thirteen with long straight black hair and serious eyes, wearing a plain "
          "dark blue sweater")
COMM = ("a tiny old Japanese man only two feet tall with a black beard and hair tied in an ancient topknot, "
        "wearing white ancient Asuka-period court robes and a small sword at his waist")
ELDER = "a frail very old Japanese man in his nineties with thin white hair, lying in a plain white bed"
YUZU = "a Japanese woman in her early thirties with shoulder-length black hair, wearing a plain beige coat"

SCENES = [
    # 떠나는 화가
    f"{PAINTER} sitting alone at a kitchen table in a small apartment, looking down, soft window light",
    f"{PAINTER} driving alone on an empty coastal road in the rain, seen through the windshield, side profile",
    "a grey winter sea with gentle waves along a deserted rocky coast in northern Japan, wide shot",
    f"{PAINTER} standing alone on a cold empty beach looking at the sea, seen from behind",
    # 산속 집과 아틀리에
    "a small old wooden Japanese house on a forested mountain ridge, morning mist in the valley below, wide shot",
    "a quiet mountain valley covered in green forest with low clouds drifting, wide shot",
    "a bright empty artist's studio with wooden floor, a blank canvas on an easel by a large window, morning light",
    "close-up of oil paint tubes, brushes in a jar and a wooden palette with mixed colors on a table",
    f"{PAINTER} standing in front of a blank canvas on an easel, holding a brush, thinking, window light",
    "rain falling on the green leaves of a forest outside a wooden window, close-up",
    # 다락방과 그림
    "a dim wooden attic with sloping roof beams, a shaft of sunlight through a small vent, dust in the air",
    "a small grey owl perched quietly on a wooden beam in an attic, looking at the camera, soft light",
    "a long object wrapped in plain brown paper and tied with string leaning against an attic wall, close-up",
    f"{PAINTER} kneeling in an attic unwrapping a long package of brown paper, light from a small vent",
    "a traditional Japanese nihonga painting on paper of ancient Asuka-period figures, a young swordsman "
    "stabbing an old knight in white robes, a woman and a servant watching in horror, flat mineral colors",
    f"{PAINTER} sitting on the studio floor staring intently at a painting propped against the wall, from behind",
    # 골짜기 건너 하얀 저택
    "a large modern white house with wide glass windows on a hillside across a green valley, seen from a "
    "distance, afternoon light",
    f"{MENSHIKI} standing on a terrace of a white modern house looking across the valley through the glass",
    f"{MENSHIKI} sitting very still in a wooden chair in a bright studio, posing for a portrait, calm smile",
    f"{PAINTER} painting a portrait at an easel, a seated white-haired man blurred in the background",
    "close-up of a painter's hand making bold rough brush strokes of dark color on canvas",
    # 덤불숲 돌무덤과 구덩이
    "a small old wooden shrine in a thicket of bamboo and shrubs behind a house, dappled sunlight",
    "a mound of large moss-covered square stones piled in an overgrown thicket, dappled light, close-up",
    "a small yellow excavator lifting heavy mossy stones from a mound in a forest clearing, daytime",
    "a deep round pit lined with old stone walls in a forest clearing, seen from above, daylight",
    "an old small bronze Buddhist hand bell with a wooden handle lying on dry leaves at the bottom of a stone pit",
    f"{PAINTER} kneeling at the edge of a round stone pit in the forest, looking down into it",
    # 기사단장(이데아)
    f"{COMM}, standing on a wooden studio shelf beside paint jars, looking at the viewer, warm lamp light",
    f"{COMM}, sitting on the arm of a sofa in a wooden living room, gesturing while talking, daylight",
    f"{PAINTER} sitting on a sofa looking in astonishment at {COMM} standing on the low table, daylight",
    # 마리에
    f"{MARIYE} sitting on a wooden chair in a bright studio, posing for a portrait, looking straight ahead",
    f"close-up portrait of {MARIYE}, calm unreadable expression, soft window light",
    f"{MARIYE} walking alone along a narrow forest path on the mountain, seen from behind, dappled light",
    f"{MARIYE} standing at the edge of a green valley looking across at a distant white house",
    # 요양원의 노화가
    f"{ELDER} in a quiet bright nursing home room with a window onto trees, eyes half open",
    f"{PAINTER} sitting beside the bed of {ELDER} in a quiet bright room, looking at him",
    "a snowy Vienna street in the 1930s with old stone buildings, a young Japanese art student in a long coat "
    "walking alone, period film still",
    # 사라진 소녀
    f"{MENSHIKI} standing alone in a dim empty walk-in closet full of old women's dresses, troubled face",
    "an empty wooden chair in a bright studio, an unfinished portrait of a girl on the easel behind it",
    # 메타포의 세계
    "a narrow rocky path along a wide dark slow river in a dim otherworldly landscape under a pale grey sky",
    "a mysterious tall figure in a long grey cloak with a wide hat hiding his face, standing beside a small "
    "wooden boat on a calm misty river, soft grey light",
    f"{PAINTER} crawling through a very narrow rock tunnel toward a faint light ahead, dim warm light",
    "a dense dark forest of tall bare trees in thick white mist, faint light from above, mysterious",
    f"{PAINTER} sitting exhausted at the bottom of a deep round stone pit, a circle of sky far above",
    # 귀환
    f"{PAINTER} climbing out of a stone pit on a metal ladder into a sunny forest clearing",
    f"{YUZU} and {PAINTER} sitting quietly across from each other at a small café table, soft daylight",
    f"{PAINTER} gently tucking a sleeping toddler girl into a small bed, soft lamp light, warm atmosphere",
    "a small old wooden Japanese house on a forested mountain ridge in soft evening light, mist in the valley",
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
