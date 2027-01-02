# USCM 홈페이지 (www.uscm.co.kr)

Cloudflare Pages 프로젝트 `uscm-site`가 이 저장소의 `main`을 자동 배포합니다. `preview` 브랜치는 https://preview.uscm-site.pages.dev 로 미리보기 배포됩니다.

- 정적 페이지: 루트의 *.html, css/, js/, img/
- 상품 페이지 6개: `_tools/make_service_pages.py`로 생성 (about.html의 머리말·헤더·푸터 사용)
- 문의 접수: 브라우저에서 사내전산 문의함(Supabase RPC inquiry_submit, p_source 포함)에 저장 (js/site.js)
- 메일 알림: DB 트리거 inquiries_mail_notify(pg_net) → Google Apps Script 웹앱 "USCM 홈페이지 문의 메일 알림"(okkim32275@gmail.com) → ceo@uscm.co.kr
- 추적: `js/track.js` 맨 위 TRACK 값(GA4 ID, 구글광고 전환 라벨, 네이버 공통키)
