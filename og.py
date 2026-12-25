#!/usr/bin/env python3
"""링크를 공유할 때 보이는 그림을 만든다: assets/og/<언어>.jpg (1200x630).

    python3 -I og.py

첫 화면의 제목과 앱 홈 사진(assets/screens/<언어>/home.webp)을 site.css의 휴대폰 틀에 넣어 Chrome으로 찍는다.
제목(`LANDING`의 h1)이나 앱 홈 모양이 바뀌면 다시 돌린다.
"""
import functools
import http.server
import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import threading

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
sys.dont_write_bytecode = True   # 레포에 __pycache__를 남기지 않는다
spec = importlib.util.spec_from_file_location("build", ROOT / "build.py")
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)

LINE = {"en": "AI budget app for iPhone", "ko": "아이폰 AI 가계부 앱", "ja": "iPhoneのAI家計簿アプリ", "es": "App de gastos con IA para iPhone"}


def page(lang):
    a, b = site.LANDING[lang]["h1"]
    shot = site.frame(f'<img src="/moo/assets/screens/{lang}/home.webp" alt="">')
    return f"""<!doctype html><html lang="{lang}"><meta charset="utf-8"><link rel="stylesheet" href="/moo/assets/site.css">
<style>
  body {{ width: 1200px; height: 630px; overflow: hidden; position: relative; background: #fff; }}
  .glow {{ position: absolute; right: -60px; top: -40px; width: 760px; height: 760px; border-radius: 50%;
    background: radial-gradient(closest-side, rgba(198, 243, 107, .75), rgba(198, 243, 107, .22) 62%, transparent); }}
  .say {{ position: absolute; left: 84px; top: 0; height: 630px; width: 660px; display: flex; flex-direction: column; justify-content: center; }}
  .name {{ display: flex; align-items: center; gap: 18px; font-size: 34px; font-weight: 600; letter-spacing: -.01em; }}
  .name img {{ width: 72px; height: 72px; border-radius: 17px; }}
  h1 {{ margin: 38px 0 22px; font-size: 68px; line-height: 1.18; font-weight: 600; letter-spacing: -.035em; }}
  h1 span {{ display: block; }}
  p {{ margin: 0; font-size: 29px; color: var(--ink-2); }}
  .phone {{ --w: 336px; position: absolute; right: 104px; top: 62px; }}
</style>
<div class="glow"></div>
<div class="say"><div class="name"><img src="/moo/assets/icon.png" alt="">Moo</div>
<h1><span>{site.esc(a)}</span><span>{site.esc(b)}</span></h1><p>{site.esc(LINE[lang])}</p></div>{shot}</html>"""


class Serve(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        lang = self.path.removeprefix("/og-")
        if lang not in site.LANGS:
            self.path = self.path.removeprefix("/moo")
            return super().do_GET()
        body = page(lang).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_):
        pass


def main():
    out = ROOT / "assets" / "og"
    out.mkdir(parents=True, exist_ok=True)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Serve, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with tempfile.TemporaryDirectory() as folder:
        for lang in site.LANGS:
            still = pathlib.Path(folder) / f"{lang}.png"
            subprocess.run([CHROME, "--headless=new", f"--user-data-dir={folder}/profile", "--no-first-run", "--hide-scrollbars",
                            "--force-device-scale-factor=2", "--window-size=1200,630", "--virtual-time-budget=4000",
                            f"--screenshot={still}", f"http://127.0.0.1:{server.server_port}/og-{lang}"],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
            image = Image.open(still).convert("RGB").resize((1200, 630), Image.LANCZOS)
            image.save(out / f"{lang}.jpg", "JPEG", quality=88, optimize=True, progressive=True)
            print(lang, (out / f"{lang}.jpg").stat().st_size // 1024, "KB")
    server.shutdown()


if __name__ == "__main__":
    main()
