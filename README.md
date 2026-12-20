# Moo

https://wlswo.me/moo/ : Moo: Powerful Money Mate 앱의 소개, 지원, 개인정보 처리방침. 영어(기본), 한국어, 일본어, 스페인어.

`wlswo.me`는 `wlswo.github.io`의 커스텀 도메인이라 이 레포(`moo`)는 `wlswo.me/moo/`에서 열린다.

- 글은 모두 `build.py`의 `TEXT`에 있다. 고친 뒤 `python3 -I build.py`를 돌리고 올린다.
- 소개 페이지의 글은 `LANDING`, 끝의 자주 묻는 질문은 `TEXT`의 `faq` 중 `FAQ_PICK`에 고른 것(지원 페이지와 같은 글).
- 기능 영상은 `assets/video/<언어>/<기능>.mp4`(첫 장면은 같은 이름의 .webp). 모두 홈이 아니라 그 기능 화면에서 시작한다(홈부터 보이면 다 같은 영상처럼 보여서). 첫 화면 휴대폰의 앱 홈은 `assets/screens/<언어>/home.webp`. 둘 다 앱 레포의 `design/site/record.sh`로 다시 만든다(가로 880px 영상, 960px 사진). `screens.py`(App Store 스크린샷에서 화면을 꺼내던 것)를 돌리면 home.webp가 작은 사진으로 돌아가니 쓰지 않는다.
- 휴대폰은 `build.py`의 `frame()`이 그린다(티타늄 테두리, 베젤, 옆 버튼, 유리, 그림자, 첫 화면은 옆면 두께까지). 크기는 CSS `--w` 하나. 휴대폰 밑의 얇은 흰 줄은 영상이 지난 만큼 찬다(`.play`).
- 들어올 때의 손글씨 로고는 앱 스플래시(앱 레포 `design/splash/reference/script.js`)와 같은 길과 시간표다. 탭마다 한 번 나오고, 누르면 넘어간다.
- moo 그림(`MOO`)은 앱의 `BuffaloArt.cells`와 같은 칸이다. 앱에서 바꾸면 여기도 바꾼다.
- 움직임은 `assets/site.js`와 `site.css`. 스크립트가 없어도 모두 보이고, 움직임 줄이기를 켜면 멈춘다.
- App Store Connect: 지원 URL `https://wlswo.me/moo/support/`(언어마다 `/moo/ko/support/` 등), 개인정보 처리방침 URL `https://wlswo.me/moo/privacy/`.
- 문의: moo@wlswo.me
