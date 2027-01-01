#!/usr/bin/env python3
"""「영원한 천국」(정유정) Flux 무드 이미지 배치 생성
사진풍. 세 공간: 롤라(빛의 가상세계) / 이집트 사막 / 유빙이 밀려온 겨울 서해의 재활시설.
해상=긴 검은 머리·회색 원피스 / 경주=짧은 검은 머리·검은 패딩 / 제이=안경·남색 패딩 / 지은=묶은 머리·크림색 스웨터.
⛔ 간판·화면·명찰·칩·거리·시계 금지(글자). 피·시신·칼부림은 그리지 않는다.
    SEED_BASE=109000 .venv/bin/python scripts/gen_flux_heaven.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Eternal_Heaven_flux"))   # 검수 후 옮긴다

BASE = ("realistic cinematic photography, clear and bright enough daylight, shallow depth of field, "
        "no logos, no text, no letters, no writing anywhere, no watermark, no signature")
HAE = "a Korean woman in her thirties with long straight black hair, wearing a plain light grey dress"
GYE = "a Korean man in his thirties with short black hair, wearing a plain black padded winter jacket"
JAY = "a Korean man in his thirties with thin round glasses and short black hair, wearing a plain navy padded winter jacket"
JIE = "a Korean woman in her thirties with tied back black hair, wearing a cream knit sweater"

SCENES = [
    # 롤라
    "an endless calm mirror-like water surface under a bright pale sky with soft glowing particles of light, surreal, wide shot, no people",
    "a long white corridor with many plain white open doors and soft light coming out, surreal, no people",
    f"{HAE}, standing on a mirror-like water surface under a bright pale sky, seen from behind, wide shot",
    f"{HAE}, calm thoughtful face, soft white glowing background, close-up portrait",
    f"{HAE}, reaching one hand toward floating glowing particles of light, medium shot",
    "thousands of tiny golden light particles forming the shape of a walking man, pale bright background, surreal",
    "an empty old theater with rows of plain red velvet seats and soft warm light, no people",
    "one single empty red velvet chair in a bright white empty room, no people",
    f"{HAE}, walking on an empty foggy country road at dawn, seen from behind, wide shot",
    "an old Korean country house with a big pine tree in the yard, foggy morning, no people",
    f"{HAE} and a Korean man in his thirties with short black hair in a white shirt, sitting face to face at a plain wooden table, medium shot",
    "a Korean man in his thirties with short black hair in a plain white shirt, tired honest face, plain pale wall, close-up portrait",
    # 사막
    "vast golden desert dunes under a clear blue sky, wide shot, no people",
    "white chalk rock formations in the Egyptian white desert, soft morning light, wide shot, no people",
    "one single fennec fox sitting on golden sand, big ears, looking at the camera, close-up, no people",
    "one single fennec fox walking across a sand dune, side view, soft sunlight, no people",
    "a Korean woman in her thirties with long black hair in a beige scarf and a Korean man in his thirties with thin round glasses in a linen shirt, sitting side by side on a sand dune, seen from behind, wide shot",
    "a Korean woman in her thirties with long black hair and a Korean man in his thirties with thin round glasses, smiling at each other in the golden desert, close-up",
    "two lines of footprints crossing a smooth golden sand dune, no people",
    f"{HAE}, lying on golden desert sand with eyes closed, peaceful face, close-up",
    # 경주의 과거
    "a Korean man in his thirties with short black hair in a plain white therapist uniform, standing in a bright empty treatment room with one padded table, medium shot",
    "an empty padded treatment table in a bright plain white room, no people",
    "a Korean man in his thirties with short black hair in a black suit, standing alone with lowered head in front of a plain white wall, medium shot",
    "a young Korean man about twenty with messy black hair in a grey hoodie, sitting alone on a wooden porch, sad quiet face, medium shot",
    "a young Korean man about twenty in a grey hoodie with a backpack walking away on an empty country road, seen from behind, wide shot",
    "a wooden toy train on a wooden floor in soft window light, close-up, no people",
    "two little Korean brothers running barefoot on a grassy yard, seen from behind, warm sunlight",
    "a Korean man in his thirties with short black hair sitting on the floor of an empty room with his head in his hands, window light, medium shot",
    "plain small tents under a concrete bridge in winter daylight, no people",
    # 유빙과 삼애원
    "huge white drift ice sheets covering a winter sea, pale daylight, wide shot, no people",
    "blocks of blue white drift ice crashing against dark rocks with white spray, close-up, no people",
    "a large plain grey concrete building alone on a snowy cape above a frozen sea, wide shot, no people",
    f"{GYE}, standing on a snowy cliff and looking at a sea full of drift ice, seen from behind, wide shot",
    f"{GYE}, tense face, snowy blurred background, close-up portrait",
    f"{JAY}, quiet sad face, snowy blurred background, close-up portrait",
    f"{GYE} and {JAY}, walking side by side on a snowy path, medium shot",
    f"{JAY}, looking back over his shoulder in a plain concrete corridor, medium shot",
    "a plain empty concrete corridor with daylight coming from the far end, no people",
    "an elderly Korean homeless man with a grey beard in a worn brown coat, sitting by a wood stove, warm light, close-up",
    "a group of middle aged Korean men in worn plain winter coats sitting around a wood stove, listening, warm light, medium shot",
    "one line of footprints in fresh snow leading into a pine forest, pale dawn light, no people",
    f"{GYE}, running through a snowy pine forest, medium shot",
    f"{GYE}, carrying another man in a navy padded jacket on his back through deep snow, side view, wide shot",
    "snow falling over a frozen sea with drift ice, pale daylight, wide shot, no people",
    # 지은
    f"{JIE}, smiling softly by a bright window, close-up portrait",
    "a Korean bride in a simple white dress and a Korean groom with short black hair in a dark suit, standing together in a small bright plain room, smiling, medium shot",
    f"{GYE} and {JIE}, walking hand in hand on a snowy beach, seen from behind, wide shot",
    # 백지·결말
    "a completely blank white landscape of snow under a white sky with one tiny distant man walking, minimal, wide shot",
    f"{GYE}, standing firm and staring straight ahead with determined eyes, strong wind, snow, close-up",
    "a tall dark silhouette of a man in a long black coat standing in white fog on snow, wide shot",
    f"{GYE}, standing opposite a dark silhouette of a man in a long coat on a snowy field, tense, wide shot",
    f"{GYE}, rising up from the snow on one knee, breathing hard, determined face, medium shot",
    f"{GYE}, walking alone on an endless empty road through a snowy plain toward the sunrise, seen from behind, wide shot",
    f"{HAE}, sitting alone on golden desert sand and looking at the far horizon, seen from the side, wide shot",
    f"{HAE}, with one tear on her cheek and a faint smile, desert sunlight, close-up portrait",
    "one single gray wolf standing on a snowy hill, looking ahead, pale sunlight, no people",
    "sunrise over a sea of drift ice, warm golden light on the ice, wide shot, no people",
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
            seed = int(os.environ.get("SEED_BASE", "109000")) + i * 100 + k * 7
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
