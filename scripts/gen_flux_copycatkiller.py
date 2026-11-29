#!/usr/bin/env python3
"""「모방범」(미야베 미유키) Flux 무드 이미지 배치 생성

사회파 추리소설 — 1996년 도쿄 공원의 이른 아침(소년과 개) → 실종·기다리는 가족(두부 가게 노인)
→ 걸려오는 전화·조롱당하는 유족 → 취재하는 르포 작가·수사 회의 → 산길 추락 사고(차량은 원경)
→ 범인들의 과거(학교·폐건물·산장) → 대중과 언론(카메라·마이크·조명, 화면 없이) → 연대와 회복.
잔혹 묘사(팔·시신)는 쓰지 않고 빈자리·기다림으로 암시한다.
글자 차단은 소재 선택으로 한다 ([[project_flux_text_problem]]) — 신문·TV 화면·간판·노렌·전화 액정·표지판은 쓰지 않는다.
인물은 장면마다 「Japanese … black hair」 명시, 도시 거리는 피하고 공원·실내·클로즈업 위주.
BASE 는 사진풍 「35mm period film still」(서명 0), 밤 장면은 쓰지 않는다(밝기).

    SEED_BASE=84000 .venv/bin/python scripts/gen_flux_copycatkiller.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Copycat_Killer_flux"))   # 검수 후 옮긴다

BASE = ("35mm period film still, 1990s Japan, natural daylight, "
        "bright enough to see clearly, not dark, light film grain, "
        "no logos, no text, no letters, no signs, no writing anywhere, no watermark, no signature")

BOY = "a Japanese teenage boy of seventeen with short black hair, wearing a grey hooded jacket"
OLD = "a Japanese man in his seventies with short grey hair, wearing a white cotton work apron over a grey shirt"
WRITER = "a Japanese woman in her early thirties with bob-cut black hair, wearing a beige trench coat"
DET = "a Japanese detective in his fifties with greying black hair, wearing a rumpled dark suit"
GIRL = "a Japanese young woman in her twenties with long black hair, wearing a pale blue blouse"
SISTER = "a Japanese woman in her mid twenties with black hair tied back, wearing a dark cardigan"
MAN = "a handsome Japanese man around thirty with neat black hair, wearing a white shirt and dark jacket"

SCENES = [
    # 공원의 아침
    "a quiet city park in early morning mist with tall zelkova trees and an empty path, wide shot, soft morning light",
    f"{BOY} walking a shiba inu dog along a misty park path at dawn, wide shot, soft morning light",
    "a shiba inu dog sniffing the grass near a plain green metal bin in a park, low angle, shallow depth of field, morning light",
    f"{BOY} standing frozen in a park, pale and shocked, medium shot, soft morning light",
    "a ladies' brown leather handbag lying alone on a park bench, shallow depth of field, morning light",
    "plain blue tarp sheets and police officers in dark uniforms at the edge of a park seen from afar, wide shot, overcast daylight",
    # 실종과 기다림
    f"{GIRL} smiling in a sunny park, portrait photograph, soft daylight",
    "an empty neatly made bed in a young woman's tidy bedroom with a window, soft daylight",
    f"{OLD} pressing fresh white tofu blocks in water in a small traditional tofu shop kitchen, medium shot, morning light",
    "close-up of white tofu blocks floating in a steel water tank, shallow depth of field, soft light",
    f"{OLD} sitting alone at a low table in a tatami room beside a black rotary telephone, waiting, medium shot, window light",
    "close-up of a black rotary telephone on a low wooden table in a tatami room, shallow depth of field, soft daylight",
    f"close-up of {OLD} holding a telephone receiver to his ear with a grim face, shallow depth of field, window light",
    "an empty public telephone booth made of glass in a park, wide shot, overcast daylight",
    # 취재와 수사
    f"{WRITER} writing in a notebook at a small desk by a window in an apartment, medium shot, soft daylight",
    f"{WRITER} talking quietly with {BOY} on a park bench, medium shot, soft afternoon light",
    f"{DET} studying photographs spread on a long table in a plain police meeting room, medium shot, fluorescent and window light",
    f"{DET} standing by a window with arms crossed, deep in thought, close-up, soft daylight",
    "a corkboard covered with blank index cards and red string in a plain office, shallow depth of field, daylight",
    "a crowd of reporters with large television cameras and boom microphones gathered outside a plain grey building, wide shot, daylight",
    "close-up of a large shoulder-mounted television camera lens, shallow depth of field, daylight",
    # 산길과 사고
    "a winding mountain road through autumn forest in Gunma, aerial wide shot, soft daylight",
    "a guardrail broken at the edge of a mountain road above a steep forested slope, wide shot, overcast daylight",
    "a wrecked old sedan car lying far down a steep wooded ravine seen from the road above, wide shot, overcast daylight",
    # 범인들의 세계
    "an abandoned concrete building overgrown with ivy on a mountainside, wide shot, overcast daylight",
    "inside an empty abandoned concrete room with broken windows and fallen leaves, wide shot, soft daylight",
    "three Japanese schoolboys in black gakuran uniforms walking on a riverside embankment, seen from behind, wide shot, afternoon light",
    "a chubby Japanese schoolboy in a black gakuran uniform sitting alone on school steps, medium shot, afternoon light",
    "a small noodle shop kitchen with a pot of boiling water and wooden soba trays, shallow depth of field, warm daylight",
    "a plump kind-faced Japanese man around thirty in a white cook's jacket rolling soba dough, medium shot, warm daylight",
    "a lonely wooden mountain cabin among cedar trees, wide shot, overcast daylight",
    "close-up of a man's hand holding a pen over a blank notebook page, shallow depth of field, cold daylight",
    # 대중과 언론
    f"{MAN} sitting under bright studio lights in a television studio seen from behind the cameras, wide shot",
    f"{MAN} smiling confidently under bright studio lights, close-up, shallow depth of field",
    f"{SISTER} sitting with lowered eyes under studio lights beside an empty chair, medium shot",
    "a Japanese family watching from a sofa in a living room, seen from behind, faces lit by a glow, soft daylight",
    "rows of empty audience seats facing a bright stage in a theater, wide shot, warm light",
    f"close-up of {SISTER} crying quietly at a window, shallow depth of field, grey daylight",
    # 연대와 회복
    f"{OLD} and {BOY} standing side by side at a riverbank, seen from behind, wide shot, soft evening light",
    f"{BOY} and a Japanese teenage girl with a black ponytail walking a shiba inu dog on a riverside path, wide shot, afternoon light",
    f"{WRITER} looking out over the city from a rooftop, seen from behind, wide shot, soft daylight",
    "white chrysanthemums laid on a stone step, shallow depth of field, soft daylight",
    "morning sunlight breaking through clouds over Tokyo rooftops, wide shot",
    "a park path in spring with cherry blossom petals falling, wide shot, bright daylight",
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
            seed = int(os.environ.get("SEED_BASE", "84000")) + i * 100 + k * 7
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
