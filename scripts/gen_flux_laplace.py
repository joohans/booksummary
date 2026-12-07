#!/usr/bin/env python3
"""「라플라스의 마녀」(히가시노 게이고) Flux 무드 이미지 배치 생성

현대 일본 온천지·화산 골짜기의 황화수소 사고 → 지구화학자 아오에의 현장 조사 → 바람과 낙하를 미리 아는 마도카 →
사라진 청년 겐토 → 영화감독 아마카스 가족의 비극 → 연구소·뇌 수술 → 토네이도 → 폐허의 다운버스트.
⚠️ 현대 일본 거리·온천 간판·노렌은 한자 글자가 붙는다 → 자연·골짜기·실내 맨벽·얼굴 클로즈업 위주
([[project_flux_text_problem]]). 시계·지도·책·모니터 화면은 쓰지 않는다. 인물마다 「Japanese … black hair」 명시.

    SEED_BASE=93000 .venv/bin/python scripts/gen_flux_laplace.py 2     # 장면당 2장
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

FLUX = os.environ.get("FLUX_URL", "http://192.168.0.150:9010/generate")
OUT = Path(os.environ.get("FLUX_OUT", "assets/images/Laplaces_Witch_flux"))   # 검수 후 옮긴다

BASE = ("35mm film still, contemporary mystery drama, cool natural daylight, shallow depth of field, "
        "bright enough to see clearly, not dark, muted teal, grey and ochre tones, light film grain, "
        "no logos, no text, no letters, no numbers, no writing anywhere, no signs, no watermark, no signature")

MADOKA = ("a Japanese young woman around twenty with long straight black hair and sharp cat-like eyes, "
          "wearing a plain dark navy coat")
AOE = ("a Japanese man in his late forties with short black hair streaked with grey and rimless glasses, "
       "wearing a plain beige field jacket")
KENTO = ("a pale Japanese young man in his early twenties with messy black hair and calm distant eyes, "
         "wearing a plain grey hooded jacket")
TAKEO = "a broad-shouldered Japanese man in his fifties with a crew cut, wearing a plain dark suit"
NAKAOKA = "a Japanese detective in his forties with short black hair, wearing a plain rumpled grey suit"
SAISEI = ("a Japanese man in his late fifties with swept-back grey hair and a trimmed beard, "
          "wearing a plain black turtleneck")

SCENES = [
    # 온천 골짜기의 죽음
    "a steaming volcanic valley in the Japanese mountains with yellow sulfur-stained rocks and white vapor rising, wide shot",
    "close-up of yellow sulfur crystals around a hissing volcanic vent, wisps of white steam, macro",
    "a narrow mountain hiking trail descending into a misty hollow with bare grey rocks, autumn trees above",
    "a still natural hot spring pool among rocks in a forest, steam drifting over the water, early morning",
    # 아오에의 조사
    f"{AOE} crouching on grey volcanic rocks holding a handheld gas detector, white steam behind him",
    f"{AOE} looking down into a misty hollow with a thoughtful frown, wind in his hair, side profile",
    f"{NAKAOKA} standing on a mountain path with his hands in his coat pockets, overcast sky",
    f"{AOE} and {NAKAOKA} talking on a gravel path beside a steaming valley, seen from a distance",
    "close-up of glass test tubes with pale yellow liquid in a rack on a plain white lab bench, soft window light",
    f"{AOE} examining a rock sample under a desk lamp in a plain university laboratory, plain white walls",
    # 마도카의 등장
    f"{MADOKA} standing alone at the edge of a steaming valley looking at the sky, wind blowing her hair",
    f"close-up portrait of {MADOKA} with an intense knowing gaze, soft overcast light, shallow depth of field",
    f"{MADOKA} holding out her open palm to feel the wind on a grassy hillside, eyes half closed",
    "a single paper balloon drifting in the wind over a green mountain valley, clear sky",
    "dry autumn leaves swirling in a small whirlwind on a stone path, motion blur",
    f"{MADOKA} catching a falling leaf in mid-air without looking, close-up of her hand",
    # 보디가드 다케오
    f"{TAKEO} standing guard beside a black sedan on a quiet mountain road, watchful expression",
    f"{TAKEO} and {MADOKA} walking side by side along a riverside path, he a step behind her",
    f"{TAKEO} watching in quiet astonishment as something unseen happens, close-up portrait",
    # 사라진 청년 겐토
    f"{KENTO} standing alone in a dim empty hallway with plain white walls, looking back over his shoulder",
    f"close-up portrait of {KENTO} with an expressionless face and faraway eyes, cool light",
    f"{KENTO} sitting on a park bench at dusk watching pigeons scatter, calm and still",
    f"{KENTO} standing on a rooftop in strong wind with his hood down, grey clouds racing overhead",
    # 영화감독의 가족
    f"{SAISEI} standing on a film set behind a vintage film camera on a tripod, studio lights, no text",
    "a warmly lit family dining room in a modern Japanese house with an empty table set for four, nostalgic mood",
    "a faded family photograph lying face up on a wooden table showing a smiling father, mother, daughter and son, blurred faces",
    f"close-up of {SAISEI} with a cold, unreadable smile, dramatic side light",
    "an empty child's bedroom with a neatly made bed and a closed window, quiet sad afternoon light",
    # 연구소와 뇌
    "a clean modern hospital corridor with plain white walls and soft light, empty",
    "a plain operating room with surgical lights above an empty table, cool clinical tones, no screens",
    "an abstract glowing visualization of neurons and branching nerve fibers in blue light, scientific illustration",
    f"{KENTO} lying asleep in a hospital bed with a bandage around his head, soft morning light",
    "a Japanese surgeon in his fifties with grey hair wearing a white coat, standing by a hospital window, thoughtful",
    # 라플라스의 악마
    "ripples spreading across the surface of still dark water from a single falling drop, macro, high speed",
    "swirling patterns of smoke curling in still air against a plain dark grey background, fluid dynamics",
    "billiard balls scattering across a green felt table in a plain room, motion frozen mid-collision",
    "thousands of tiny dust particles floating in a beam of sunlight in a dark room",
    # 토네이도
    "a dark tornado funnel touching down over flat green farmland under a heavy grey sky, wide shot",
    "a girl of ten with black hair in a yellow raincoat standing in a field looking up at swirling storm clouds, seen from behind",
    f"{MADOKA} sitting alone on the steps of a quiet house looking at the sky, sorrowful expression",
    # 폐허의 다운버스트
    "an abandoned concrete building overgrown with ivy on a remote hillside, broken windows, overcast sky",
    "the inside of a ruined concrete building with collapsed beams and rubble, light pouring through holes in the roof",
    f"{SAISEI} and {KENTO} facing each other in a ruined concrete hall, tense standoff, dust in the air",
    "a violent downburst of wind flattening tall grass and bending trees on a hillside, dark clouds, dramatic",
    "a dark blue car speeding along a muddy dirt road toward an abandoned building, rain and wind",
    f"{MADOKA} standing in the rubble of a ruined building, dust settling around her, light breaking through clouds",
    # 결말
    f"{AOE} standing alone on a quiet campus path in autumn, fallen leaves, contemplative",
    f"{MADOKA} looking out a large window at a calm blue sky with a faint smile, soft daylight",
]
# 2차(필요 시)
SCENES2 = [
    # 1차 폐기 보충: 촬영 장비 상표·한자 벽·서양인 사진·번호판을 피한다
    f"{SAISEI} sitting alone in a director's folding chair in an empty dim film studio, soft spotlight, plain dark background",
    "a faded old photograph of a smiling Japanese family of four with black hair lying on a wooden table, soft focus, warm light",
    f"{SAISEI} and {KENTO} facing each other in a bare ruined concrete hall with plain grey walls, tense standoff, dust in the air, wide shot",
    f"close-up of {KENTO} staring coldly at someone off-screen inside a ruined building with plain grey walls, dust in light",
    "a dark car seen from far away driving on a muddy road through a windswept field toward an abandoned building, rain, wide shot",
    f"{AOE} gripping a steering wheel with a determined face, rain on the windshield, seen from inside the car",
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
