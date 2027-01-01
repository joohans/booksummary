#!/usr/bin/env python3
"""「폭풍의 언덕」(에밀리 브론테) Flux 무드 이미지 배치 생성
1770~1800년대 영국 요크셔 황야. 사진풍. 인물은 옷 색으로 구분한다:
히스클리프=검은 머리·검은 외투 / 캐서린=짙은 갈색 머리·짙은 녹색 드레스 / 에드거=금발·연한 파란 외투 /
캐시=금발·하늘색 드레스 / 헤어턴=갈색 머리·갈색 조끼 / 린턴(아들)=창백한 금발 소년.
⛔ 묘비·편지·책 표지·현판 금지(글자). 밤 장면은 낮 그늘로(밝기 60 이상).
    SEED_BASE=107000 .venv/bin/python scripts/gen_flux_wuthering.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Wuthering_Heights_flux"))   # 검수 후 옮긴다

BASE = ("period drama film still, late 18th century rural Yorkshire England, natural soft daylight, clear and bright enough, "
        "shallow depth of field, realistic photography, muted earthy colors, "
        "no logos, no text, no letters, no writing anywhere, no watermark, no signature")
HEA = "a tall man with black wavy hair and dark eyes, wearing a long black 18th century coat and white neckcloth"
CAT = "a young woman with long dark brown curly hair, wearing a dark green 18th century dress"
EDG = "a slim gentle young man with neat blond hair tied back, wearing a pale blue 18th century coat"
CTY = "a young woman with long golden blonde hair, wearing a light sky blue 18th century dress"
HAR = "a sturdy young man with short brown hair, wearing a brown wool waistcoat over a rough white shirt"
HIN = "a man with messy reddish brown hair and a stubbled face, wearing a dark red 18th century coat"

SCENES = [
    # 황야·저택
    "a lonely old grey stone farmhouse on top of a windswept moor hill, heavy clouds, wide shot, no people",
    "rolling moorland covered with purple heather under fast moving clouds, wide shot, no people",
    "a few stunted thorn trees bent to one side by the wind on a bare hill, cloudy sky, no people",
    "a narrow dirt path crossing an empty moor toward a distant stone house, soft mist, no people",
    "an elegant pale country mansion in a green valley park with tall trees, sunny, distant wide shot, no people",
    "a big stone fireplace with a warm fire in an old farmhouse kitchen, wooden chairs, no people",
    "snow blowing over a dark stone farmhouse on a moor in pale daylight, no people",
    # 어린 시절
    "a kind old man in a long grey coat standing at a farmhouse door with a small ragged black-haired boy beside him, medium shot",
    "portrait of a small boy with messy black hair and dark eyes, ragged brown clothes, plain stone wall behind, head and shoulders",
    "a little girl with dark curly hair in a green dress and a black-haired boy in brown clothes running through purple heather, seen from behind, wide shot",
    "a little girl with dark curly hair in a green dress laughing in the wind on a moor, head and shoulders",
    "a black-haired boy and a dark curly haired girl sitting side by side on a big rock looking over the moor, seen from behind",
    "a sulky teenage boy with reddish brown hair in a dark red coat glaring, head and shoulders, plain stone wall behind",
    "a black-haired teenage boy in a rough linen shirt carrying a bundle of hay in a farm stable, side view",
    # 청혼·엿듣기
    f"{EDG}, smiling shyly in a bright drawing room, head and shoulders",
    f"{CAT} and {EDG} standing apart by a tall bright window, looking at each other, medium shot",
    f"{CAT}, troubled face, looking down by a warm fireplace, head and shoulders",
    "a black-haired young man in a rough linen shirt standing in the shadow behind a half open wooden door, hurt expression, medium shot",
    "a black-haired young man in a rough brown coat walking away alone over a moor in the rain, seen from behind, wide shot",
    f"{CAT} standing alone in the rain on a moor, hair wet, seen from behind, wide shot",
    "rain running down an old small paned window, grey daylight, close-up, no people",
    # 귀환·복수
    f"{HEA}, standing at the gate of a country house, proud cold face, medium shot",
    f"portrait of {HEA}, intense stare, plain dark grey wall behind, head and shoulders",
    f"{HIN} slumped asleep at a wooden table beside an empty glass, medium shot",
    "scattered gold coins and a pewter cup on a rough wooden table, warm firelight, blurred background, no people",
    "a young woman with light blond curls in a pale yellow 18th century dress, frightened sad face, plain stone wall behind, head and shoulders",
    f"{HEA} riding a black horse across an open moor, side view, wide shot",
    # 캐서린의 죽음
    f"{CAT} in a white shawl, pale and ill, leaning on white pillows, soft window light, head and shoulders",
    f"{HEA} leaning his forehead against the trunk of a bare tree at dawn, grieving, side view, medium shot",
    "an empty wooden cradle beside a bright window with a white curtain, no people",
    "a lonely green hillside by a low stone wall, wild heather, soft morning fog, no people",
    "white flower petals scattered on a white pillow, soft light, close-up, no people",
    # 다음 세대
    f"{CTY}, laughing, walking in a sunny green park, medium shot",
    "a pale sickly teenage boy with light blond hair wrapped in a grey blanket in a big armchair, medium shot",
    f"{CTY}, anxious face, standing beside a locked heavy wooden door, medium shot",
    "an old iron key in the lock of a heavy dark wooden door, close-up, no people",
    f"an older stern version of {HEA}, grey streaks in his hair, sitting in a high-backed chair by a fireplace, medium shot",
    f"{HAR}, shy and sullen look, plain stone wall behind, head and shoulders",
    # 결말
    f"an older tired version of {HEA}, grey streaks in his hair, gazing out of a window with longing, side view, head and shoulders",
    "an open window with rain blowing in and a white curtain moving, old wooden room, grey daylight, no people",
    "an old wooden bed beside an open window, wet window sill, pale morning light, no people",
    f"{CTY} and {HAR} sitting side by side at a wooden table with one open blank book, smiling, warm window light, medium shot",
    f"{CTY} and {HAR} walking side by side through blooming purple heather in calm sunlight, seen from behind, wide shot",
    "spring primroses and wallflowers blooming by an old stone farmhouse wall, sunny, close-up, no people",
    "calm golden evening light over a wide heather moor, a single white moth in the foreground, no people",
    "an open farmhouse gate with sunlit flowers and the moor beyond, no people",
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
            seed = int(os.environ.get("SEED_BASE", "107000")) + i * 100 + k * 7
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
