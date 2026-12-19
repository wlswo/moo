# Moo

https://wlswo.me/moo/ : Moo: Powerful Money Mate 앱의 소개, 지원, 개인정보 처리방침. 영어(기본), 한국어, 일본어, 스페인어.

`wlswo.me`는 `wlswo.github.io`의 커스텀 도메인이라 이 레포(`moo`)는 `wlswo.me/moo/`에서 열린다.

- 글은 모두 `build.py`의 `TEXT`에 있다. 고친 뒤 `python3 -I build.py`를 돌리고 올린다.
- 소개 페이지의 글은 `LANDING`, 앱 화면은 `assets/screens/<언어>/`. 앱 레포에서 App Store 스크린샷을 새로 찍으면 xcresult에서 꺼낸 폴더로 `python3 -I screens.py <폴더>`를 돌려 다시 만든다.
- 기능 영상은 `assets/video/<언어>/<기능>.mp4`(첫 장면은 같은 이름의 .webp). 앱 레포의 `design/site/record.sh`로 다시 만든다.
- 들어올 때의 손글씨 로고는 앱 스플래시(앱 레포 `design/splash/reference/script.js`)와 같은 길과 시간표다. 탭마다 한 번 나오고, 누르면 넘어간다.
- moo 그림(`MOO`)은 앱의 `BuffaloArt.cells`와 같은 칸이다. 앱에서 바꾸면 여기도 바꾼다.
- 움직임은 `assets/site.js`와 `site.css`. 스크립트가 없어도 모두 보이고, 움직임 줄이기를 켜면 멈춘다.
- App Store Connect: 지원 URL `https://wlswo.me/moo/support/`(언어마다 `/moo/ko/support/` 등), 개인정보 처리방침 URL `https://wlswo.me/moo/privacy/`.
- 문의: moo@wlswo.me
