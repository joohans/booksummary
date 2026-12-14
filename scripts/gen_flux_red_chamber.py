#!/usr/bin/env python3
"""「홍루몽」(조설근) Flux 무드 이미지 배치 생성
하늘을 기운 돌·옥 → 가씨 저택(영국부)·할머니 → 보옥과 대옥·보채 → 대관원(연못·버드나무·꽃 묻기·시회)
→ 쇠락(빈 정원·떨어진 꽃·눈) → 대옥의 죽음 암시(꺼진 촛불·흩어진 꽃잎) → 눈 덮인 들판을 떠나는 승려 뒷모습.
⚠️ 청대 건물 정면·문·누각은 한자 현판이 붙는다 → 연못·바위·버드나무·꽃·실내 맨벽·손 클로즈업 위주.
⛔ 책·두루마리·붓글씨·족자·편지는 글자가 붙으므로 그리지 않는다(시를 짓는 장면도 손과 빈 종이 대신 꽃·찻잔으로).
인물마다 「Chinese … black hair」, 사진풍 35mm period film still BASE(서명 0). 밝기 ≥60(흐린 낮·등불 아닌 낮빛).
    SEED_BASE=99500 .venv/bin/python scripts/gen_flux_red_chamber.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Dream_of_the_Red_Chamber_flux"))   # 검수 후 옮긴다

BASE = ("35mm period film still, 18th century Qing dynasty China, soft natural daylight, shallow depth of field, "
        "bright enough to see clearly, not dark, rich but gentle colors, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no signs, no watermark, no signature")
BAOYU = ("a handsome Chinese teenage boy of fifteen with long black hair tied up under a small gold hair crown, "
         "wearing a red silk robe, a small white jade stone on a red cord around his neck")
DAIYU = ("a slender pale Chinese young woman of fifteen with long black hair in a simple bun with one jade hairpin, "
         "delicate melancholy face, wearing a pale green silk robe")
BAOCHAI = ("a serene round-faced Chinese young woman of sixteen with black hair in an elegant bun, "
           "wearing a pale apricot silk robe, a small plain golden locket on her chest")
GRANNY = "a dignified elderly Chinese noblewoman in her eighties with white hair, wearing a dark plum silk robe"
XIFENG = "a sharp-eyed beautiful Chinese woman in her twenties with black hair in an ornate bun with gold pins, wearing a crimson silk robe"
MONK = "a Buddhist monk with a shaved head in a plain grey robe"

SCENES = [
    # 하늘을 기운 돌
    "a single smooth grey stone lying alone on a misty mountain slope above the clouds, dreamlike, wide shot",
    "a small glowing white jade stone resting in an open palm, close-up, soft light",
    "a crimson flower plant growing beside a clear stream in a misty fairy-tale landscape, dewdrops, close-up",
    f"{MONK} and an old Taoist priest in a patched robe walking together on a misty mountain path, seen from behind",
    # 가씨 저택
    "a wide courtyard of a grand Chinese mansion with grey roof tiles and red lacquered pillars, seen from a high angle, plain walls, no plaques",
    "a long covered corridor with red pillars and a garden on one side, sunlight and shadows, empty",
    f"{GRANNY} sitting on a carved wooden couch in a bright room with plain walls, smiling kindly",
    f"{GRANNY} holding the hand of {BAOYU}, warm indoor daylight, plain walls",
    f"{XIFENG} standing confidently in a courtyard giving orders, plain wall behind her",
    "young maids in pale blue robes carrying tea trays along a garden path, soft daylight, seen from behind",
    # 보옥과 대옥·보채
    f"{DAIYU} arriving at a grand gate courtyard with a small bundle, looking around shyly, plain walls",
    f"{BAOYU}, smiling, close-up portrait, soft window light, plain background",
    f"{DAIYU}, close-up portrait, a tear on her cheek, soft window light, plain background",
    f"{BAOCHAI}, close-up portrait, calm gentle smile, soft daylight, plain background",
    f"{BAOYU} and {DAIYU} sitting together on a garden rock under blossoming peach trees, talking quietly",
    f"{BAOYU} and {BAOCHAI} standing in a bright room comparing a jade stone and a golden locket, plain walls",
    "a small white jade stone and a small golden locket lying side by side on red silk, close-up",
    f"{DAIYU} looking out of a round window at bamboo, pensive, soft green light",
    # 귀비·대관원
    "a magnificent procession of red silk lanterns and canopies approaching a palace garden at dusk, seen from afar, warm glow",
    "a vast classical Chinese garden with a lotus pond, zigzag stone bridge and weeping willows, bright day, wide shot",
    "strange tall limestone rocks beside a pond with koi fish, classical Chinese garden, close-up",
    "a small arched stone bridge over a stream lined with willows, soft morning mist",
    "a quiet bamboo grove with a narrow stone path, dappled sunlight",
    "a pavilion with upturned eaves seen across a lotus pond, reflections in still water, no plaques",
    f"young Chinese women in pastel silk robes laughing in a garden full of peonies, seen from behind",
    f"{DAIYU} burying fallen peach blossom petals with a small hoe and a silk bag beside a stream, melancholy, petals in the air",
    "fallen pink peach blossom petals floating on a stream, close-up",
    f"{BAOYU} and young women sitting around a low table in a garden pavilion drinking tea, crab shells on plates, autumn chrysanthemums",
    "white chrysanthemums and a small cup of warm wine on a stone table, close-up, autumn light",
    f"young Chinese women in fur-lined capes standing in a snowy garden with red plum blossoms, bright winter day",
    "red plum blossoms covered with fresh snow, close-up",
    f"{BAOYU} in a red fur-lined cape walking through a snowy garden holding a branch of red plum blossoms",
    # 쇠락
    "an empty garden pavilion with dry leaves blowing across the floor, overgrown pond, late autumn, melancholy",
    "withered lotus leaves in a grey pond under an overcast sky",
    f"{GRANNY} lying ill in bed with a worried family around her, bright plain room",
    f"{XIFENG} sitting alone, exhausted and pale, in a dim plain room with afternoon light",
    "soldiers in Qing dynasty uniforms carrying wooden chests out of a courtyard, seen from afar, overcast",
    "empty courtyard with scattered belongings and an overturned chair, overcast day",
    # 사랑의 끝
    f"{BAOYU} looking lost and dazed, sitting by a window, his neck bare without the jade, soft light",
    "a bride in a red silk wedding veil sitting on a bed in a room decorated with red silk, candles, close-up from behind",
    f"{DAIYU} lying pale and weak in bed, a white silk handkerchief in her hand, soft grey daylight",
    "a burning brazier with silk handkerchiefs curling in the flames, close-up",
    "an empty bamboo-shaded courtyard house with a closed door, quiet afternoon, fallen bamboo leaves",
    "a single candle just blown out with a thin trail of smoke, plain background, close-up",
    # 출가·꿈의 끝
    f"{MONK} and a young monk in a red cape walking away across a vast snowy plain, seen from behind, wide shot",
    "a vast white snowy field under a pale sky, empty and clean, wide shot",
    "a smooth grey stone lying in snow at the foot of a misty mountain, quiet ending",
    "red sunset clouds over misty distant mountains, dreamlike, wide shot",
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
            seed = int(os.environ.get("SEED_BASE", "99500")) + i * 100 + k * 7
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
