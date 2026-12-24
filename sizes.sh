#!/bin/sh
# 기능 영상을 작은 크기로도 만든다: assets/video/<언어>/<기능>-<가로>.mp4
# 브라우저는 영상을 많이 줄여 그리면 글씨와 줄무늬가 깨진다. 그래서 화면에 그려지는 크기에 가까운 것을 골라 쓴다
# (assets/site.js의 SIZES와 같은 가로). 영상을 다시 찍은 뒤(앱 레포 design/site/record.sh) 한 번 돌린다: sh sizes.sh
cd "$(dirname "$0")" || exit 1
for src in assets/video/*/*.mp4; do
  case "$src" in *-[0-9][0-9][0-9].mp4) continue ;; esac
  for width in 340 440 560 700; do
    echo "$src $width"
  done
done | xargs -P 6 -L 1 sh -c 'ffmpeg -v error -y -i "$0" -an -vf "scale=$1:-2:flags=lanczos" -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -movflags +faststart "${0%.mp4}-$1.mp4" || echo "failed: $0 $1"'
