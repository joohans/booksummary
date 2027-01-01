#!/usr/bin/env python3
"""「달팽이 식당」(오가와 이토) Flux 무드 이미지 배치 생성
2000년대 일본 산골. 사진풍. 인물은 옷·머리로 구분한다:
링고=짧은 검은 단발·흰 셔츠·베이지 앞치마 / 엄마=긴 갈색 파마머리·붉은 카디건 / 구마 씨=덩치 큰 수염 난 남자·초록 작업복 /
슈이치=은발 섞인 머리·남색 재킷 / 엘메스=분홍 돼지.
⛔ 간판·메뉴판·병·편지·책·거리 금지(글자). 도축 장면은 그리지 않는다. 여러 마리 금지.
    SEED_BASE=108000 .venv/bin/python scripts/gen_flux_snail.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/The_Restaurant_of_Love_Regained_flux"))   # 검수 후 옮긴다

BASE = ("realistic photography, natural soft daylight, clear and bright enough, shallow depth of field, warm gentle colors, "
        "no logos, no text, no letters, no writing anywhere, no watermark, no signature")
RIN = "a young Japanese woman in her twenties with short black bob hair, wearing a plain white shirt and a beige linen apron"
MOM = "a Japanese woman in her fifties with long wavy brown hair, wearing a red cardigan"
KUM = "a big sturdy Japanese man in his fifties with a short beard, wearing plain green work clothes"
SHU = "a gentle Japanese man in his fifties with greying hair, wearing a navy jacket"

SCENES = [
    # 상실·귀향
    "a completely empty small apartment room with bare wooden floor and pale curtains, afternoon light, no people",
    "a young Japanese woman with short black bob hair in a grey coat standing in an empty bare room, seen from behind, medium shot",
    "a round brown glazed ceramic pickling crock with a wooden lid on a bare wooden floor, window light, close-up, no people",
    "a young Japanese woman with short black bob hair in a grey coat holding a round brown ceramic crock in her arms, close-up, calm sad face",
    "a young Japanese woman with short black bob hair looking out of a bus window at green mountains, side view, close-up",
    "green forested mountains with morning mist in a quiet Japanese valley, wide shot, no people",
    "a narrow country path between rice fields toward forested mountains, wide shot, no people",
    "a young Japanese woman with short black bob hair in a grey coat walking on a mountain country path, seen from behind, wide shot",
    "a young Japanese woman with short black bob hair touching her throat gently with one hand, sad quiet face, plain pale wall, close-up",
    # 엄마와 엘메스
    f"{MOM}, standing with a stern face in front of a plain wooden wall, medium shot",
    "one single clean pink pig standing on green grass in sunlight, side view, no people",
    "close-up portrait of one single pink pig with gentle eyes, soft green background, no people",
    "a young Japanese woman with short black bob hair kneeling beside one single pink pig in a grassy yard, smiling softly, medium shot",
    f"{MOM}, sitting beside one single pink pig on the grass and smiling warmly, medium shot",
    "an old wooden storage shed beside a big tree in a mountain village garden, sunny, no people",
    # 식당
    f"{KUM}, carrying a wooden plank on his shoulder in a sunny garden, medium shot",
    f"{RIN}, painting a wooden wall white with a wide brush, seen from the side, medium shot",
    "a tiny cozy dining room with one wooden table and two chairs, wildflowers in a plain glass, bare white wall, window light, no people",
    "a small snail on a fresh green leaf with water drops, macro photo, no people",
    f"{RIN}, chopping fresh vegetables on a wooden board by a window, medium shot",
    "fresh colorful vegetables and herbs in a woven basket on a wooden table, close-up, no people",
    f"{RIN}, stirring a steaming pot in a small bright wooden kitchen, medium shot",
    "a plain white bowl of steaming red curry with pomegranate seeds on a wooden table, close-up, no people",
    "a plain white bowl of pale creamy vegetable soup with tiny flower petals, steam rising, close-up, no people",
    "an elderly Japanese woman with white hair in a plain black dress, sitting at a wooden table with a bowl of soup, gentle tears, medium shot",
    "a shy teenage Japanese couple in plain white shirts sitting at a wooden table with two bowls of soup, smiling, medium shot",
    f"{KUM}, eating curry with a spoon at a wooden table, moved face, medium shot",
    "one small brown rabbit in a plain wooden box lined with soft cloth, close-up, no people",
    f"{RIN}, standing in a garden picking red pomegranates from a tree, medium shot",
    "red ripe pomegranates on a tree branch in sunlight, close-up, no people",
    # 겨울·엄마의 고백
    "a small wooden cottage in deep snow with mountains behind, pale daylight, no people",
    "fresh snow on tree branches in a quiet mountain forest, pale sunlight, no people",
    "one brown owl sitting on a wooden beam in a soft lit attic, close-up, no people",
    "a plain ceramic bowl of rice with hot green tea poured over it, steam, wooden table, close-up, no people",
    f"{MOM}, sitting at a low wooden table and looking down quietly, soft window light, close-up",
    f"{MOM} and a young Japanese woman with short black bob hair in a white shirt, sitting side by side on a wooden porch looking at the garden, seen from behind, medium shot",
    f"{MOM} and {SHU}, sitting close together on a garden bench and smiling, medium shot",
    # 잔치
    "a Japanese woman in her fifties with long wavy brown hair in a simple white wedding dress standing in a sunny green garden, smiling, medium shot",
    "a Japanese woman in her fifties in a simple white dress and a Japanese man in his fifties in a navy suit standing together under a blossoming tree, medium shot",
    "a long wooden table with white cloth and many plates of colorful food in a green garden, sunny, no people",
    f"{RIN}, holding a large white plate of food with both hands and smiling softly, green garden behind, medium shot",
    "a young Japanese woman with short black bob hair resting her forehead gently against one single pink pig, eyes closed, soft light, close-up",
    # 상실·비둘기·회복
    "white spring blossoms falling on green grass, soft light, no people",
    "a young Japanese woman with short black bob hair in a dark navy dress standing alone on a green hill, seen from behind, wide shot",
    f"{RIN}, sitting alone at an empty wooden table with her head lowered, soft pale light, medium shot",
    "one grey wild pigeon flying over green trees in a bright sky, close-up, no people",
    "one single grey feather lying on a wooden window sill, soft light, close-up, no people",
    "a fig tree with big green leaves and figs in sunlight, close-up, no people",
    "a roasted small bird with herbs on a plain white plate, wooden table, warm window light, close-up, no people",
    f"{RIN}, sitting at a wooden table with eyes closed, tasting food with a fork, peaceful face, window light, close-up",
    f"{RIN}, standing by an open window and smiling with tears, bright morning light, close-up",
    f"{RIN}, opening the wooden door of a small cottage to a sunny green garden, medium shot",
    "morning sunlight over a quiet green mountain valley, wide shot, no people",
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
            seed = int(os.environ.get("SEED_BASE", "108000")) + i * 100 + k * 7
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
