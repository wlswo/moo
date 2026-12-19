#!/usr/bin/env python3
"""소개 페이지의 앱 화면을 만든다: assets/screens/<언어>/<이름>.webp.

앱 레포(~/dev/hope)의 `LanguageShotTests`가 찍은 6.9" 사진을 xcresult에서 꺼낸 폴더를 준다.
    python3 -I screens.py <꺼낸 폴더>
스페인어 페이지는 스페인(유로) 화면을 쓴다.
"""
import json
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "assets" / "screens"
WIDTH = 720  # 화면에 360px로 그리고 2배 화면에서도 또렷하게
SHOTS = {
    "home": "10 home",
    "budget": "14 budget",
    "spend": "13 spend",
    "bills": "20 upcoming",
    "log": "30 log",
    "goals": "40 goals",
    "auto": "51 apple pay",
}
LANGS = ["en", "ko", "ja", "es"]


def main():
    raw = pathlib.Path(sys.argv[1])
    found = {}
    for test in json.load(open(raw / "manifest.json")):
        for item in test.get("attachments", []):
            tag, _, name = item["suggestedHumanReadableName"].split("_0_")[0].partition(" ")
            found[(tag, name)] = raw / item["exportedFileName"]
    total = 0
    for lang in LANGS:
        folder = OUT / lang
        folder.mkdir(parents=True, exist_ok=True)
        for key, name in SHOTS.items():
            image = Image.open(found[(lang, name)]).convert("RGB")
            assert image.size == (1320, 2868), (lang, name, image.size)
            image = image.resize((WIDTH, round(WIDTH * 2868 / 1320)), Image.LANCZOS)
            path = folder / f"{key}.webp"
            image.save(path, "WEBP", quality=82, method=6)
            total += path.stat().st_size
    print(f"{len(LANGS) * len(SHOTS)}장, {total // 1024} KB")


main()
