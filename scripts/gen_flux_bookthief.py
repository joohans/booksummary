#!/usr/bin/env python3
"""「책도둑」(마커스 주삭) Flux 무드 이미지 배치 생성

1939년 겨울 기차 → 눈 덮인 묘지(동생의 장례, 첫 책) → 뮌헨 근처 작은 마을의 힘멜 거리 → 양부모 한스(아코디언)·로자
→ 밤의 글 공부(지하실 벽에 글자 — 글자 대신 손·촛불로) → 루디와 거리·강가 → 광장의 책 화형(타다 남은 책)
→ 시장 부인 일자의 서재 → 유대인 청년 막스(지하실) → 공습·방공호 낭독 → 폐허.
글자 차단은 소재 선택으로 한다 ([[project_flux_text_problem]]) — 책 표지·책장·간판·깃발·군중은 글자가 붙으므로
책은 닫힌 낡은 가죽 책의 옆모습·손 클로즈업으로만, 군중 대신 소수 인물로. 「Nazi」·깃발·완장은 쓰지 않는다.
BASE 는 사진풍 「35mm period film still」(서명 0).

    SEED_BASE=82000 .venv/bin/python scripts/gen_flux_bookthief.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/The_Book_Thief_flux"))   # 검수 후 옮긴다

BASE = ("35mm period film still, 1940s German period film, natural daylight, "
        "bright enough to see clearly, not dark, light film grain, "
        "no logos, no text, no letters, no signs, no writing anywhere, no watermark, no signature")

LIESEL = ("a thin German girl of ten with light brown hair in two braids and serious dark eyes, "
          "wearing a worn grey wool dress and a brown knitted cardigan")
HANS = ("a tall thin kind German man around fifty with short grey hair and gentle eyes, "
        "wearing a worn white shirt with rolled sleeves and braces")
ROSA = ("a short stout German woman around fifty with grey hair in a tight bun and a stern face, "
        "wearing a plain dark dress and a white apron")
RUDY = ("a skinny German boy of ten with bright lemon-blond hair and a cheeky grin, "
        "wearing grey shorts, braces and a white shirt")
MAX = ("a thin pale young man in his twenties with dark feathery hair, stubble and tired kind eyes, "
       "wearing a worn dark wool coat")
ILSA = ("a pale quiet German woman around forty with dark hair pinned up and sad eyes, "
        "wearing an elegant grey dress")

BOOK = "a small closed old book with a worn plain black leather cover, seen from the side"

SCENES = [
    # 기차와 묘지
    "a steam train crossing a snowy German countryside in winter, wide shot, pale grey daylight",
    f"close-up of {LIESEL} looking out of a frosted train window, shallow depth of field, soft winter light",
    "a small snowy village cemetery with bare trees and a fresh grave being dug, two workmen with shovels, wide shot, pale daylight",
    f"{LIESEL} in a dark winter coat standing in the snow beside a small grave, wide shot, pale daylight",
    f"close-up of a girl's small hand picking up {BOOK} from the snow, shallow depth of field, soft winter light",
    # 힘멜 거리와 양부모
    "a narrow cobblestone lane of small plain two-storey houses in a small German town, no shops, overcast daylight, wide shot",
    f"{HANS} and {ROSA} standing at the door of a small plain house greeting a girl, daylight",
    f"close-up of {ROSA} with arms crossed and a stern face in a plain kitchen, shallow depth of field, daylight",
    f"{HANS} playing an accordion in a plain kitchen, warm afternoon light",
    f"close-up of an old accordion in a man's hands, shallow depth of field, warm light",
    f"{HANS} sitting on the edge of a bed at night comforting {LIESEL}, warm candle light, bright enough to see",
    # 글 공부
    f"{HANS} and {LIESEL} sitting together at a kitchen table at night with {BOOK}, warm lamp light",
    f"close-up of a man's paint-stained hand and a girl's hand on {BOOK}, shallow depth of field, warm lamp light",
    f"{LIESEL} smiling proudly at a kitchen table, warm morning light",
    # 루디
    f"{RUDY} and {LIESEL} racing each other down a cobblestone lane, daylight, wide shot",
    f"{RUDY} and {LIESEL} sitting on a grassy riverbank, summer daylight",
    f"close-up of {RUDY} grinning, shallow depth of field, summer daylight",
    f"{RUDY} and {LIESEL} walking through an apple orchard, summer daylight, wide shot",
    f"{RUDY} and {LIESEL} playing football with other children in a cobblestone lane, daylight, wide shot",
    # 책 화형
    "a large bonfire of burning books in a small town square at dusk, smoke rising, wide shot, orange firelight",
    f"close-up of glowing embers and burning pages in a bonfire, shallow depth of field, orange firelight",
    f"{LIESEL} hiding a smoking small book under her cardigan in an empty town square after dark, warm glow of embers",
    # 일자 헤르만의 서재
    "a large elegant stone villa on a hill above a small German town, daylight, wide shot",
    f"{ILSA} standing in a doorway of an elegant house, daylight",
    f"{LIESEL} standing in awe in a grand wood-panelled room with tall windows and soft sunlight, shallow depth of field",
    f"{LIESEL} sitting in a large armchair reading a book by a tall window, warm sunlight, shallow depth of field",
    f"{ILSA} and {LIESEL} sitting quietly by a tall window, warm sunlight",
    # 막스
    f"{MAX} standing in a dark doorway at night with rain on his coat, dim warm light from inside, bright enough to see",
    f"{HANS} leading {MAX} down a narrow wooden staircase to a basement, warm lantern light",
    f"{MAX} sitting on a mattress in a plain stone basement with a lantern, warm light, bright enough to see",
    f"{LIESEL} and {MAX} sitting on the floor of a stone basement talking, warm lantern light",
    f"close-up of {MAX} smiling gently, shallow depth of field, warm lantern light",
    f"{LIESEL} carrying a snowman made of snow down basement stairs in a bucket, warm light, playful",
    f"{LIESEL} sitting beside a sleeping {MAX} reading aloud, warm lantern light",
    f"close-up of {LIESEL} looking up through a small basement window at the sky, shallow depth of field, daylight",
    # 전쟁
    "a long column of tired thin men in ragged clothes walking along a country road, soldiers in grey uniforms beside them, overcast daylight, wide shot",
    f"{HANS} handing a piece of bread to an exhausted old man on a road, overcast daylight",
    f"{LIESEL} reading aloud from a book to frightened neighbours sitting in a crowded stone cellar, warm lamp light",
    "searchlights and grey smoke over the rooftops of a small German town at dusk, wide shot",
    f"close-up of {LIESEL} writing in a notebook with a pencil in a basement, shallow depth of field, warm lamp light",
    # 폐허와 하늘
    "the ruins of a small street of houses after a bombing, rubble and dust, grey morning light, wide shot",
    f"{LIESEL} standing alone in rubble covered with dust, grey morning light, wide shot",
    "a vast sky with dramatic colours at dawn over a small German town, wide shot",
    "an old accordion lying in grey rubble, shallow depth of field, soft grey light",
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
            seed = int(os.environ.get("SEED_BASE", "82000")) + i * 100 + k * 7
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
