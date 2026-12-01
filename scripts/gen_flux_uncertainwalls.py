#!/usr/bin/env python3
"""「도시와 그 불확실한 벽」(무라카미 하루키) Flux 무드 이미지 배치 생성

열일곱 살 소년·열여섯 살 소녀(강가·여름 풀밭) → 벽 안의 도시(높은 벽·문지기·외뿔 짐승·강과 버드나무·
오래된 꿈을 읽는 도서관) → 떼어 놓은 그림자·웅덩이 → 후쿠시마 산골 마을 도서관(고야스 씨·베레모·치마,
옛 양조장 건물·장작 난로) → 노란 파카의 소년 → 커피숍의 여자 → 눈 내리는 산골 → 다시 벽.
⚠️ 시계탑은 숫자가 붙는다 → 「tower」 대신 지붕·벽만. 책장은 책등 글자 → 도서관은 「꿈 알」 선반·빈 열람 테이블로.
   거리·간판 금지, 밤 금지(밝기). 인물은 장면마다 「Japanese … black hair」 명시 ([[project_flux_text_problem]]).

    SEED_BASE=87000 .venv/bin/python scripts/gen_flux_uncertainwalls.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/The_City_and_Its_Uncertain_Walls_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, dreamlike quiet atmosphere, soft natural light, shallow depth of field, "
        "bright enough to see clearly, not dark, light film grain, muted colors, "
        "no logos, no text, no letters, no signs, no writing anywhere, no watermark, no signature")

BOY = "a Japanese teenage boy of seventeen with short black hair, wearing a plain white short-sleeved shirt"
GIRL = "a Japanese teenage girl of sixteen with long straight black hair, wearing a plain navy summer dress"
ME = "a quiet Japanese man in his mid forties with short black hair, wearing a plain dark grey coat"
ME_L = "a quiet Japanese man in his mid forties with short black hair, wearing a plain navy sweater"
HER = "a pale Japanese girl of sixteen with long straight black hair and an expressionless face, wearing a plain grey wool dress"
KEEPER = "a burly Japanese man in his fifties with a shaved head, wearing a plain brown leather vest"
KOYASU = "an elderly Japanese man with white hair wearing a navy beret and a long plain dark green wool skirt, gentle smile"
YSB = "a thin Japanese boy of sixteen with black hair and a distant gaze, wearing a plain bright yellow hooded parka"
CAFE = "a Japanese woman in her late thirties with black hair tied back, wearing a plain cream apron over a grey sweater"
WALL = "an immense ancient wall of weathered grey bricks, taller than any building, stretching across the land"

SCENES = [
    # 열일곱의 여름
    f"{BOY} and {GIRL} sitting side by side on a grassy riverbank in summer, sunlight on the water, wide shot",
    f"{GIRL} looking far away with a faint sad smile, summer wind in her hair, green trees behind, close-up",
    f"{BOY} and {GIRL} walking barefoot through shallow clear river water, holding their shoes, soft afternoon light",
    f"{GIRL} drawing a small map with a pencil on plain blank paper, only lines and shapes, close-up of hands",
    f"{BOY} lying in tall summer grass looking at white clouds, wide shot",
    f"{BOY} standing alone on an empty riverbank in late summer, looking at the place where someone used to sit, back view",
    # 벽 안의 도시
    f"{WALL}, a small quiet town of old stone houses and red roofs inside, soft hazy afternoon light, aerial wide shot",
    f"{WALL} seen from a meadow, a single heavy wooden gate, soft mist, wide shot",
    f"{KEEPER} standing beside a heavy wooden gate in a high grey brick wall, holding a small plain knife, stern face",
    "a herd of slender golden-furred beasts each with a single white horn walking through a misty meadow at dusk, soft warm light",
    "close-up of a golden-furred beast with a single white horn lying in autumn grass, gentle eyes",
    "a calm wide river flowing through an old stone town with willow trees along the bank and a small stone bridge, soft morning mist",
    "a sandbank in a quiet river with tall willow trees, mist on the water, wide shot",
    f"{ME} walking alone across an old stone bridge in an ancient quiet town, mist, wide shot",
    f"{ME} and {HER} walking side by side along a riverside path lined with willows, soft evening light but bright",
    f"{HER} sitting at a plain wooden table in a dim old room with a single oil lamp glowing warmly, looking down",
    "rows of pale egg-shaped glowing objects resting on plain wooden shelves in a quiet old room, soft warm light, shallow depth of field",
    f"close-up of a Japanese man's hands resting gently on a pale glowing egg-shaped object on a wooden table, warm light",
    f"{HER} pouring tea from a plain clay pot into a plain cup, warm lamp light, close-up",
    "an old stone house interior with a small iron stove, plain wooden chairs and a window with a frosted pane, soft light",
    # 그림자
    f"{ME} standing on a sunny meadow while his long shadow on the grass seems to turn away from him, surreal, wide shot",
    f"the shadow of a man lying separately on cobblestones, the man walking away from it, surreal, high angle",
    f"{ME} sitting on a bench beside a frail pale man who looks exactly like him, inside a fenced enclosure with bare winter trees",
    "a small fenced enclosure of plain wooden posts under a pale winter sky with bare trees, snow on the ground, wide shot",
    f"{ME} standing at the edge of a dark still pond surrounded by snow, looking at the water, wide shot",
    "a deep still pond in a snowy field reflecting a pale sky, bare trees around, quiet, wide shot",
    # 현실 — 산골 도서관
    "a small mountain village in Fukushima in late autumn, low houses with tiled roofs, forested hills, wide shot, no signs",
    "an old converted sake brewery building of dark wood and white plaster walls under autumn trees, quiet, no signs",
    f"{KOYASU} sitting by a wood stove in a quiet reading room with long wooden tables, warm light, bare plaster walls",
    f"{KOYASU} smiling and pouring tea for {ME_L} at a plain wooden table, bare white plaster walls, warm daylight",
    f"close-up of a navy beret resting on a plain wooden desk beside a cup of tea, warm daylight",
    f"{ME_L} standing alone in an empty reading room with long wooden tables and tall windows, morning light, bare walls",
    f"{ME_L} feeding firewood into a black iron wood stove, warm orange glow, close-up",
    f"{KOYASU} standing in a snowy graveyard of plain uncarved stones, looking down quietly, soft winter light",
    f"{ME_L} walking up a narrow forest path with autumn leaves, back view, wide shot",
    # 노란 파카의 소년
    f"{YSB} sitting alone at a long wooden table reading with total concentration, bare plaster walls, morning light",
    f"{YSB} staring out of a tall window at snowy hills, reflection in the glass, close-up",
    f"{YSB} handing a sheet of plain paper with a hand-drawn map of a walled town made only of lines to {ME_L}, close-up of hands",
    f"close-up of a hand-drawn map of a walled town made only of simple lines and circles on plain paper, no words",
    # 커피숍
    f"{CAFE} standing behind a plain wooden counter in a small quiet cafe, steam rising from a cup, bare walls, warm light",
    f"{ME_L} and {CAFE} sitting by a window in a small cafe with plain cups, snow falling outside, bare walls",
    # 눈과 귀환
    "a quiet mountain village covered in deep snow under a pale sky, smoke from a chimney, wide shot, no signs",
    f"{ME_L} standing in falling snow on a snowy road between bare trees, looking back, wide shot",
    f"{WALL} in soft snowfall, a small figure of a man standing before it, wide shot",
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
