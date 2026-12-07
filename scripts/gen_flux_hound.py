#!/usr/bin/env python3
"""「바스커빌가의 개」(아서 코넌 도일) Flux 무드 이미지 배치 생성
가문의 전설(휴고 바스커빌) → 베이커 가 하숙집의 의뢰 → 찰스 경의 죽음 → 런던의 헨리 경(장화·미행) →
다트무어 황무지·늪·바스커빌 저택 → 왓슨의 조사(바리모어·셀든·스테이플턴 남매) → 석실의 홈즈 →
초상화 → 안개 속 사냥개 → 그림펜 늪.
⚠️ 1880년대 런던 거리는 현대 차·간판이 붙는다 → 실내·황무지·클로즈업 위주. 편지·신문·책·시계·지도는 쓰지 않는다
([[project_flux_text_problem]]). 밤 장면은 어두워진다 → 안개 낀 낮·해질녘 약한 빛으로.
    SEED_BASE=94000 .venv/bin/python scripts/gen_flux_hound.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/The_Hound_of_the_Baskervilles_flux"))   # 검수 후 옮긴다

BASE = ("35mm period film still, Victorian England in the 1880s, soft overcast daylight, shallow depth of field, "
        "bright enough to see clearly, not dark, muted moss green, grey and brown tones, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no signs, no watermark, no signature")
HOLMES = ("a tall lean English man in his late thirties with a sharp hawk-like nose, keen grey eyes and slicked-back dark hair, "
          "wearing a plain grey Victorian tweed suit")
WATSON = ("a sturdy English man in his late thirties with a neat brown moustache and kind eyes, "
          "wearing a plain brown Victorian suit and bowler hat")
HENRY = ("a sun-tanned young man around thirty with short brown hair and a square jaw, clean-shaven, "
         "wearing a plain reddish-brown tweed suit")
MORTIMER = ("a very tall thin English man in his thirties with a long narrow face, gold-rimmed spectacles and a stoop, "
            "wearing a plain shabby black frock coat")
STAPLETON = ("a small slim clean-shaven English man in his thirties with light hair and a thin face, "
             "wearing a plain grey suit and a straw hat, holding a green butterfly net")
BERYL = ("a beautiful slender woman in her twenties with dark hair and dark eyes, "
         "wearing a plain cream Victorian dress")
BARRYMORE = "a pale tall English butler in his forties with a full square black beard, wearing a plain black butler's coat"
SELDEN = ("a wild gaunt man with a matted dark beard and tangled hair, wearing torn plain grey rags, "
          "crouching among rocks")
HOUND = "an enormous black hound, a cross between a bloodhound and a mastiff, gaunt and fierce"

SCENES = [
    # 가문의 전설
    "a grand torch-lit hall of an old English manor in the 1640s with a long wooden table and drunken revellers, candlelight, warm tones",
    "a man in a 17th century cavalier costume riding a black horse across a moonless heath at dusk, wild hair, cape flying",
    f"{HOUND} standing on a misty moorland hilltop at dusk, silhouette against a pale grey sky",
    "close-up of huge paw prints pressed into wet mud on a gravel path, early morning light",
    # 베이커 가
    f"{HOLMES} sitting in an armchair by a fireplace in a cosy Victorian sitting room, fingertips pressed together, thoughtful",
    f"{WATSON} examining a thick wooden walking stick with a silver band in his hands by a window, plain Victorian room",
    f"{MORTIMER} standing in a Victorian sitting room, nervous and earnest, warm lamplight",
    f"{HOLMES} gazing out of a rain-streaked window over grey rooftops, side profile, contemplative",
    f"close-up portrait of {HOLMES} with a piercing focused gaze, soft window light, shallow depth of field",
    # 찰스 경의 죽음
    "a long dark yew-lined alley in the grounds of an old English estate, tall clipped hedges on both sides, misty morning",
    "a wooden garden gate at the end of a hedge-lined path opening onto a wide grey moor, overcast",
    "an elderly English gentleman with white hair lying face down on a gravel path at dawn, seen from a distance, mist",
    # 런던의 헨리 경
    f"{HENRY} standing in a Victorian hotel room holding up a single brown leather boot, puzzled expression",
    "a single old black leather boot lying on a wooden floor, close-up, soft light",
    f"{HENRY} and {MORTIMER} walking together through a busy cobbled Victorian street with horse-drawn carriages, seen from behind",
    "a black horse-drawn hansom cab waiting on a foggy cobbled street, gas lamps glowing softly",
    f"{HOLMES} and {WATSON} walking briskly side by side, Victorian coats, foggy street, seen from behind",
    # 다트무어로
    "a steam train crossing the green English countryside under a grey sky, white smoke trailing, wide shot",
    "a vast bleak moorland in Devon with rolling brown hills, granite rock outcrops on the hilltops, wide shot",
    "a jagged granite tor rising from the heather on a grey moor, low clouds",
    "a horse-drawn wagonette on a narrow lane winding across a misty moor, distant hills",
    "an old grey stone manor house with two towers and ivy-covered walls standing alone at the edge of a moor, overcast",
    "a long dim wood-panelled hall of an old manor with a high ceiling and a stone fireplace, candlelight and daylight",
    # 왓슨의 조사
    f"{WATSON} walking alone across a heather moor with a walking stick, wind in his coat, wide shot",
    f"{BARRYMORE} holding a lit candle up to a dark window in a stone corridor, secretive expression",
    "a single candle flame glowing in a dark stone window at night, seen from outside, faint glow",
    f"{SELDEN} peering over a granite boulder on a moor at dusk, wild frightened eyes",
    f"{STAPLETON} running across a moor chasing a butterfly with his net, sunny patch of light",
    f"{BERYL} standing alone on a moorland path, wind in her hair, urgent worried expression",
    f"{HENRY} and {BERYL} walking together on a hillside path above the moor, talking quietly",
    "a treacherous green bog with bright moss and black pools of water, tufts of reeds, misty, wide shot",
    "a wild pony half sunk in a green bog, struggling, mist over the moor",
    "close-up of bubbles rising from dark peat water among bright green moss",
    # 석실의 홈즈
    "ancient circular stone huts in ruins on a moorland hillside, prehistoric granite walls, evening light",
    "the inside of a ruined stone hut with a blanket, a tin cup and a small cooking pot on the ground, soft light through the doorway",
    f"{HOLMES} sitting on a stone at the entrance of a prehistoric hut, smiling faintly, sunset glow over the moor",
    f"{WATSON} standing tense in a stone hut doorway, hand in his coat pocket, alert expression",
    # 셀든의 죽음
    f"{HOLMES} and {WATSON} running across a rocky moor at dusk, coats flying, urgent",
    "a figure in a reddish-brown tweed suit lying motionless at the foot of a rocky slope on a moor, seen from far away, dusk",
    # 초상화
    "a dark oil portrait of a 17th century cavalier with a cold thin face hanging on a wood-panelled wall, candlelight, no signature",
    f"{HOLMES} holding up a candle to an old oil portrait on a wall, intense gaze, dramatic side light",
    f"close-up of {STAPLETON} with a cold calculating stare, soft overcast light",
    # 안개 속의 사냥개
    "a thick bank of white fog rolling across a moor toward a small house with lit windows, twilight",
    f"{HOLMES}, {WATSON} and a short wiry police inspector crouching behind a granite boulder in fog, waiting",
    f"{HOUND} bursting out of thick white fog on a moor, a faint eerie greenish glow around its jaws, dramatic",
    f"{HENRY} running in terror along a foggy moorland path, looking back over his shoulder",
    # 그림펜 늪
    "a narrow path of wooden stakes leading into a misty green bog, grey morning light, eerie stillness",
    "a single old black leather boot lying on a tuft of reeds at the edge of a bog, close-up, mist",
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
            seed = int(os.environ.get("SEED_BASE", "94000")) + i * 100 + k * 7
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
