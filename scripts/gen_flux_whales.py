#!/usr/bin/env python3
"""「52헤르츠 고래들」(마치다 소노코) Flux 무드 이미지 배치 생성
규슈 바닷가 마을의 낡은 집 → 비 오는 날 말 못 하는 소년 → 키코의 과거(학대·간병·도쿄) → 안고·미하루와의 구원 →
치카라 → 안고의 부재 → 바다·고래·52헤르츠 → 함께 살자는 약속.
⚠️ 현대 일본 거리·가게는 한자 간판이 붙는다 → 바닷가·집 안·들판·클로즈업 위주. 인물마다 「Japanese … black hair」.
편지·책·시계·지도·포스터는 쓰지 않는다([[project_flux_text_problem]]). 밤은 어두워진다 → 흐린 낮·해질녘 약한 빛.
    SEED_BASE=95000 .venv/bin/python scripts/gen_flux_whales.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/52_Hertz_Whales_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, contemporary Japan, soft natural daylight, shallow depth of field, "
        "bright enough to see clearly, not dark, gentle sea blue, pale grey and warm wood tones, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no signs, no watermark, no signature")
KIKO = ("a slender Japanese woman in her mid twenties with shoulder-length straight black hair and a pale tired face, "
        "wearing a plain loose grey cardigan")
BOY = ("a thin Japanese boy about thirteen years old with messy overgrown black hair, wary silent eyes and a bruise on his cheek, "
       "wearing a plain faded oversized T-shirt")
ANGO = ("a gentle slim Japanese person in their late twenties with short black hair and soft kind eyes, "
        "wearing a plain white shirt and dark trousers")
MIHARU = ("a cheerful Japanese woman in her mid twenties with a short black bob haircut, "
          "wearing a plain bright yellow jacket")
CHIKARA = ("a handsome confident Japanese man around thirty with neatly styled black hair, "
           "wearing a plain dark navy suit without a tie")
MURANAKA = ("a friendly sun-tanned Japanese man around thirty with short black hair, "
            "wearing a plain blue work jumpsuit, carrying a toolbox")
GRANDMA = "an elderly Japanese woman with short grey hair and a kind wrinkled face, wearing a plain beige cardigan"

SCENES = [
    # 바닷가 마을
    "a quiet small fishing town on the coast of Kyushu seen from a green hillside, calm blue sea, overcast soft light, wide shot",
    "an old weathered wooden Japanese house with a tiled roof standing alone on a hill above the sea, overgrown garden",
    f"{KIKO} standing on the wooden veranda of an old Japanese house looking out at the sea, wind in her hair",
    "an empty tatami room in an old Japanese house with sliding paper doors open to a green garden, soft daylight",
    f"{KIKO} sitting alone on worn tatami with her knees hugged, looking at nothing, soft window light",
    "a long concrete sea wall along a calm grey ocean, nobody around, overcast",
    f"{MURANAKA} kneeling on a wooden roof fixing old tiles, blue sky behind",
    # 비 오는 날의 소년
    "heavy rain falling on a narrow country lane lined with green fields, puddles, soft grey light",
    f"{BOY} standing alone in the rain on a country lane, soaked, looking down, grey light",
    f"{KIKO} holding a clear umbrella over {BOY} in the rain, both silent",
    f"close-up of {BOY} looking up with frightened silent eyes, soft light, shallow depth of field",
    f"{BOY} wrapped in a large white towel sitting on a tatami floor, holding a cup of warm tea with both hands",
    f"{KIKO} gently cleaning a small wound on the arm of {BOY} in a kitchen, warm light",
    f"{KIKO} and {BOY} eating rice and soup together at a low wooden table, quiet, soft afternoon light",
    f"{BOY} sleeping curled up under a futon in a tatami room, peaceful face, morning light",
    f"{BOY} sitting on the veranda edge with bare feet, looking at the distant sea",
    # 고래
    "a huge blue whale gliding alone through deep blue ocean water, sunbeams from above, underwater shot",
    "the dark tail of a whale rising above the calm sea surface, distant horizon, soft light",
    "a single whale swimming far below in an endless blue ocean, tiny against the vastness, underwater",
    f"{KIKO} and {BOY} standing side by side on a rocky shore listening to the sea, seen from behind",
    "close-up of a small cassette player with headphones lying on a wooden floor, soft light",
    "gentle waves washing onto a pebbled beach, close-up, sparkling light",
    # 키코의 과거
    "a dim narrow hallway of a small Japanese apartment with shoes scattered at the entrance, gloomy afternoon",
    f"a young Japanese girl about ten with black hair sitting alone in a corner of a bare room, hugging her knees, sad",
    "an elderly man lying in a care bed in a small dim Japanese room, seen from the doorway, quiet and heavy atmosphere",
    f"{KIKO} sitting exhausted beside a care bed holding a damp towel, head bowed, grey window light",
    f"{KIKO} walking alone along a crowded Tokyo pedestrian crossing, lost expression, faces of the crowd blurred",
    # 구원 — 안고와 미하루
    f"{ANGO} and {MIHARU} kneeling beside {KIKO} who is sitting on a pavement, gentle concern, daylight",
    f"close-up of {ANGO} with a soft gentle smile, warm light, shallow depth of field",
    f"{MIHARU} laughing loudly and hugging {KIKO} in a small bright apartment",
    f"{ANGO}, {MIHARU} and {KIKO} sharing a simple dinner at a small table, laughing, warm lamp light",
    f"{ANGO} standing on a riverside embankment at sunset, hands in pockets, looking at the water",
    f"{KIKO} and {ANGO} sitting on a riverside grass slope at dusk, talking quietly",
    # 치카라
    f"{CHIKARA} smiling charmingly at {KIKO} in a modern office corridor, glass walls, daylight",
    f"{KIKO} and {CHIKARA} sitting close in a dim stylish apartment, city lights blurred outside",
    f"close-up of {CHIKARA} with a cold angry stare, harsh side light",
    f"{ANGO} standing in a doorway facing {CHIKARA} with a firm sad expression, tense",
    # 안고의 부재
    "a small empty Japanese apartment with a neatly made bed and a single chair, pale morning light through thin curtains",
    "two sealed white envelopes lying on a bare wooden table, soft light, close-up",
    f"{KIKO} crying silently with her face in her hands, sitting on a floor, grey light",
    # 마을과 사람들
    f"{GRANDMA} sitting on a wooden bench in front of an old house, peeling vegetables, gentle smile",
    f"{MIHARU} and {KIKO} walking together along a seaside road, talking seriously, overcast",
    f"{MURANAKA} and {KIKO} talking in a garden of an old house, sunny",
    # 바다로 달려간 밤과 약속
    f"{BOY} running alone toward the sea along a sandy beach at dusk, seen from behind",
    f"{KIKO} running across the sand at dusk, desperate, reaching out",
    f"{KIKO} kneeling on the beach hugging {BOY} tightly, waves behind them, soft dusk glow",
    f"close-up of {BOY} with tears on his cheeks and his mouth slightly open as if speaking for the first time, warm light",
    f"{KIKO} and {BOY} sitting together on a sea wall watching the sunrise over a calm ocean, peaceful",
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
            seed = int(os.environ.get("SEED_BASE", "95000")) + i * 100 + k * 7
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
