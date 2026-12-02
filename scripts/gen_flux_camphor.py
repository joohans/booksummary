#!/usr/bin/env python3
"""「녹나무의 파수꾼」(히가시노 게이고) Flux 무드 이미지 배치 생성

해고·체포된 청년 레이토 → 이모 치후네의 제안 → 월향신사의 거대한 녹나무(텅 빈 줄기·촛불) →
경내 청소·참배객 → 사지 유미와 아버지 → 젊은 상속자 → 사지 형제의 피아노곡·요양원 → 치후네의 노트·여행 → 녹나무.
⚠️ 신사 건물·도리이는 현판 한자가 붙는다 → 나무·숲·돌계단·맨 나무 벽 위주. 노트·악보는 글자 → 덮인 노트·건반 클로즈업만.
   밤 장면은 어둡다 → 해 질 녘·촛불 클로즈업으로. 인물은 장면마다 「Japanese … black hair」 명시 ([[project_flux_text_problem]]).

    SEED_BASE=88000 .venv/bin/python scripts/gen_flux_camphor.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/The_Camphorwood_Custodian_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, quiet warm atmosphere, soft natural light, shallow depth of field, "
        "bright enough to see clearly, not dark, light film grain, gentle colors, "
        "no logos, no text, no letters, no signs, no writing anywhere, no watermark, no signature")

REITO = "a Japanese young man in his early twenties with messy short black hair, wearing a plain grey hoodie"
REITO_W = "a Japanese young man in his early twenties with short black hair, wearing a plain dark blue work jacket"
CHIFUNE = "an elegant elderly Japanese woman around seventy with short silver hair, wearing a plain charcoal suit and pearl earrings"
YUMI = "a Japanese female university student around twenty with shoulder-length black hair, wearing a plain beige coat"
SAJI = "a Japanese man in his fifties with greying black hair, wearing a plain grey suit, tired kind face"
TAKEKI = "a slim Japanese young man in his mid twenties with neat black hair, wearing an expensive plain navy suit, uneasy face"
OLDMOM = "a frail elderly Japanese woman in her eighties with white hair, sitting in a wheelchair, wearing a plain lavender cardigan"
TREE = "a gigantic ancient camphor tree with a massive gnarled trunk and a huge spreading green crown"

SCENES = [
    # 레이토의 추락
    f"{REITO} sitting alone on a bench in a bare grey holding room, head down, soft cold light",
    f"{REITO} walking alone along an empty riverside path at dusk with hands in pockets, wide shot",
    f"close-up of a Japanese young man's hands resting on a plain metal table, soft light",
    f"{CHIFUNE} sitting very upright at a plain table facing {REITO}, serious expression, soft window light, bare walls",
    f"{CHIFUNE} standing in a quiet traditional Japanese room with tatami and shoji screens, looking out at a garden",
    # 녹나무
    f"{TREE} standing on a small forested hill, sunlight filtering through leaves, wide shot",
    f"{TREE}, low angle looking up into the vast green crown, sunbeams",
    f"close-up of the deeply furrowed bark of an ancient camphor tree with moss, soft light",
    f"a large dark hollow opening at the base of a gigantic ancient camphor tree trunk, big enough for a person to enter, soft daylight",
    f"inside the hollow of a giant tree trunk, a single candle glowing warmly on the wooden floor, textured bark walls, warm light",
    f"an old mossy stone staircase leading up through a quiet green forest toward a giant tree, wide shot, no gate",
    f"{REITO_W} sweeping fallen leaves with a bamboo broom beneath a gigantic camphor tree, morning light",
    f"{REITO_W} sitting on a stone step resting, looking up at a giant camphor tree, afternoon light",
    f"{REITO_W} lighting a candle in a small glass holder with a match, warm glow, close-up of hands",
    f"a small plain wooden caretaker's hut at the edge of a quiet forest, simple bare walls, soft morning light, no signs",
    f"{REITO_W} sitting at a low table in a small bare wooden room eating a simple meal alone, warm light",
    f"a pale full moon rising above the dark silhouette of a giant camphor tree at blue dusk, sky still bright",
    f"a thin crescent moon above a forest in early evening twilight, sky still bright blue",
    # 참배객
    f"{SAJI} walking slowly up an old mossy stone staircase in the forest at dusk, back view",
    f"{SAJI} standing before the hollow of a gigantic camphor tree holding a small candle, eyes closed, warm light",
    f"{YUMI} hiding behind a large tree trunk, peeking out curiously, soft evening light",
    f"{YUMI} and {REITO_W} talking on a stone bench in a quiet forest, soft afternoon light",
    f"{YUMI} and {REITO_W} sitting at a window table in a small cafe with plain cups, bare walls, daylight",
    f"{TAKEKI} standing awkwardly under a gigantic camphor tree, looking up, afternoon light",
    f"{TAKEKI} sitting alone in a large empty modern office with plain walls and a big window, looking lost",
    f"{TAKEKI} and {REITO_W} sitting side by side on stone steps in a forest, talking seriously",
    # 형제와 피아노
    f"close-up of a Japanese man's hands on the keys of an upright piano, warm light, shallow depth of field",
    f"an old upright wooden piano in a bright plain room of a care home, sunlight from a window, bare walls",
    f"{YUMI} playing an upright piano in a bright plain room, eyes focused, side view",
    f"{OLDMOM} listening with tears in her eyes in a bright care home room, soft light",
    f"{SAJI} kneeling beside {OLDMOM} and holding her hand, emotional, bright soft light",
    f"a Japanese boy of about ten with black hair in a plain white shirt playing an old upright piano in a sunny wooden house, nostalgic warm light",
    f"two Japanese brothers as young boys with black hair sitting side by side on a piano bench, soft sepia nostalgic light",
    f"{SAJI} sitting alone on a park bench with his face in his hands, autumn leaves, soft light",
    # 치후네
    f"{CHIFUNE} sitting alone at a desk by a window holding a closed plain leather notebook to her chest, thoughtful, soft light",
    f"close-up of a closed plain brown leather notebook on a wooden desk beside reading glasses, soft window light",
    f"{CHIFUNE} looking at herself in a plain mirror with a lost expression, soft light",
    f"{CHIFUNE} walking slowly through a quiet hotel garden with autumn maples, back view, no signs",
    f"{CHIFUNE} sitting by a train window looking at the passing countryside, soft daylight",
    f"{REITO_W} running along a seaside road searching, wide shot, soft afternoon light",
    f"{REITO_W} and {CHIFUNE} sitting side by side on a bench looking at the sea, gentle light, wide shot",
    f"{REITO_W} standing in a plain conference room speaking earnestly, bare walls, soft daylight",
    # 귀환
    f"{REITO_W} and {CHIFUNE} walking slowly up an old mossy stone staircase toward a giant camphor tree, golden afternoon light",
    f"{TREE} glowing in golden sunset light, a small figure of a young man standing beneath it, wide shot",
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
