#!/usr/bin/env python3
"""「아웃라이어」(말콤 글래드웰) Flux 무드 이미지 배치 생성
로제토 마을 → 아이스하키 생일(마태 효과) → 만 시간(함부르크 클럽·1960년대 컴퓨터실) → 천재의 함정(랭건·오펜하이머)
→ 할란 켄터키 산골(명예 문화) → 비행기(권력 거리) → 논농사와 수학 → 마리타의 KIPP → 자메이카 에필로그.
⚠️ 하키 유니폼 번호·드럼 로고·컴퓨터 화면·계기판·책·칠판은 글자·숫자가 붙는다 → 얼음·스케이트 클로즈업, 기타 손,
테이프 릴 실루엣, 구름·날개, 빈 공책으로 ([[project_flux_text_problem]]). 사진풍 35mm BASE(모서리 서명 0).
    SEED_BASE=97000 .venv/bin/python scripts/gen_flux_outliers.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Outliers_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, soft natural daylight, shallow depth of field, "
        "bright enough to see clearly, not dark, warm natural tones, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no signs, no watermark, no signature")
BOY = "a ten-year-old Canadian boy with rosy cheeks wearing a plain red knitted wool sweater and a plain wool hat"
ITALIAN = "an elderly Italian-American man with white hair and a kind wrinkled face, wearing a plain grey vest"
TEEN = "a thirteen-year-old American boy with glasses and shaggy brown hair in the late 1960s, wearing a plain striped polo shirt"
GIRL = "a twelve-year-old Latina girl with dark curly hair tied back, wearing a plain white school shirt"
FARMER = "a Chinese rice farmer in his forties with black hair and sun-browned skin, wearing a plain faded blue cotton shirt, bareheaded"
GRANDMA = "a Jamaican woman in her sixties with grey hair and a warm smile, wearing a plain pale yellow cotton dress"

SCENES = [
    # 로제토
    "a small Italian-American hillside town in Pennsylvania in the 1950s, slate-roofed stone houses on a green slope, sunny afternoon, wide shot",
    f"three generations of an Italian-American family sharing a long outdoor dinner table under grapevines, warm evening light, laughing faces",
    f"{ITALIAN} sitting on a front porch chatting with a neighbor, relaxed smile, summer afternoon",
    "neighbors talking across a low garden fence in a small hillside town, potted tomato plants, soft light",
    # 마태 효과 — 하키
    "a frozen pond in a snowy Canadian countryside, children skating far away, pine trees, bright winter sun",
    f"{BOY} lacing up ice skates on a wooden bench beside a frozen pond, breath visible in cold air",
    "close-up of a wooden hockey stick and a black puck on smooth ice, shallow depth of field, bright",
    "close-up of ice skate blades carving the ice, spray of ice shavings, sharp detail",
    f"two boys of very different heights standing side by side on a frozen pond in plain wool sweaters, one clearly taller, friendly",
    "a coach's gloved hand resting on a small boy's shoulder on an outdoor ice rink, encouraging gesture, close-up",
    "a tiny snowball rolling down a snowy slope and growing larger, playful metaphor, bright winter light",
    "a few young saplings in a row where one has grown much taller in the sunlight, others in shade, spring field",
    # 만 시간 — 함부르크·컴퓨터
    "a cramped smoky basement music club in early 1960s Germany, a young four-piece band in plain dark suits playing under a single warm spotlight, crowd silhouettes",
    "close-up of a young man's fingers playing an acoustic guitar with no markings, warm stage light, sweat on the hand",
    "a young musician asleep on a worn couch backstage at dawn, guitar leaning beside him, tired but content",
    "a rainy cobblestone harbor street at dawn in 1960s Hamburg, warehouses, wet reflections, no signs",
    f"{TEEN} sitting alone late at night in a 1960s university computer room, large grey cabinets with spinning tape reels, lit by a desk lamp",
    "close-up of spinning magnetic tape reels on a 1960s mainframe cabinet, soft focus, nostalgic light",
    f"{TEEN} walking across a quiet university campus lawn at sunrise, backpack, eager expression",
    "an old wall clock-free practice room with a lone upright piano and morning light through a window, a metronome on top",
    # 천재의 함정
    "a solitary farmhouse on a wide empty plain in Missouri, a lone man in plain work clothes standing by a fence at sunset, wide shot",
    "a strong muscular man in his forties with a thick neck and short brown hair, plain grey t-shirt, sitting thoughtfully on a farmhouse porch",
    "a brilliant young man in a 1930s tweed jacket confidently talking with an older professor in a sunlit wood-paneled hallway",
    "a mother and her young son sitting at a kitchen table talking seriously, the boy gesturing, warm 1990s American home, close-up",
    "a boy confidently asking a doctor a question in a bright examination room, his mother smiling beside him",
    "a lonely young man looking out a rain-streaked bus window, contemplative, soft grey light",
    # 할란 켄터키
    "misty green Appalachian mountain ridges in Kentucky at dawn, layered blue hills, wide shot",
    "a weathered log cabin in a narrow wooded hollow in the Appalachian mountains, smoke from the chimney, morning fog",
    "two stern bearded mountain men in 1890s plain work clothes facing each other across a creek, tense standoff, forest",
    "Scottish highland sheep grazing on a rugged misty hillside, stone wall, moody but bright overcast light",
    # 비행기 — 권력 거리
    "an airliner wing above a sea of clouds seen through a passenger window, soft golden light",
    "a passenger jet descending through heavy rain clouds at night, landing lights glowing, dramatic sky",
    "silhouettes of two pilots in a dim cockpit seen from behind, looking out at a stormy night sky, no instruments visible",
    "a young co-pilot hesitating to speak, nervous glance toward an older captain, soft cockpit light, close-up of faces",
    "an airliner flying safely above bright white clouds in clear blue sky, calm and hopeful",
    # 논과 수학
    f"{FARMER} bending over flooded rice paddies planting seedlings at sunrise, reflections in the water",
    "terraced rice paddies on a green hillside in southern China, mist in the valley, wide shot",
    "close-up of hands carefully transplanting a single rice seedling into muddy water",
    f"{FARMER} resting on the edge of a terraced paddy at dawn, tired but determined, wide landscape",
    "golden ripe rice stalks bending in the wind at harvest time, warm sunset light",
    "an East Asian schoolchild concentrating on solving a puzzle with wooden counting beads, sunny classroom, blurred background",
    # 마리타와 KIPP
    f"{GIRL} walking alone to school in the early morning darkness turning to dawn, city sidewalk, backpack",
    f"{GIRL} studying at a kitchen table late in the evening, a plain blank notebook and a pencil, focused face",
    "a bright modern middle school classroom with students raising hands eagerly, warm sunlight, blurred faces",
    "close-up of a young student's hand writing in a blank notebook with a pencil, soft light",
    # 자메이카 에필로그
    "lush green Jamaican hills above a sugarcane field under a bright blue Caribbean sky, wide shot",
    f"{GRANDMA} sitting on the veranda of a small wooden house surrounded by tropical flowers, proud smile",
    "a young Jamaican woman in a 1950s plain cotton dress waving goodbye at a sunlit harbor, hopeful",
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
            seed = int(os.environ.get("SEED_BASE", "97000")) + i * 100 + k * 7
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
