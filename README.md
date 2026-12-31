# USCM 홈페이지 (www.uscm.co.kr)

Cloudflare Pages 프로젝트 `uscm-site`가 이 저장소의 `main`을 자동 배포합니다. `preview` 브랜치는 https://preview.uscm-site.pages.dev 로 미리보기 배포됩니다.

- 정적 페이지: 루트의 *.html, css/, js/, img/
- 상품 페이지 6개: `_tools/make_service_pages.py`로 생성 (about.html의 머리말·헤더·푸터 사용)
- 문의 접수: `functions/api/inquiry.js` (사내전산 문의함 저장 + FormSubmit 메일). 사본 메일 주소는 Cloudflare 환경변수 `NOTIFY_CC`
- 추적: `js/track.js` 맨 위 TRACK 값(GA4 ID, 구글광고 전환 라벨, 네이버 공통키)
