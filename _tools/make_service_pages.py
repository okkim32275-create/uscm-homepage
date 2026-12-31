"""상품 페이지 6개 생성기 — about.html의 머리말·헤더·푸터를 그대로 쓰고 본문만 채운다.
사용: python3 _tools/make_service_pages.py  (저장소 루트에서)
"""
import html, json, re

SITE = 'https://www.uscm.co.kr'
VER = '20261231'
tpl = open('about.html', encoding='utf-8').read()
head_end = tpl.index('</head>')
head = tpl[:head_end]
body_start = tpl.index('<body')
main_start = tpl.index('<main>')
footer_start = tpl.index('<footer')
header_block = tpl[tpl.index('>', body_start) + 1:main_start]
footer_block = tpl[footer_start:]
flow = re.search(r'<div class="p-flow-wrapper">.*?</div></div>', tpl, re.S).group(0)

SERVICES = [
    dict(slug='reward', type='리워드 마케팅', nav='리워드 마케팅',
         title='리워드 마케팅 | 네이버 플레이스·쇼핑 리워드, 오퍼월 — 유에스씨엠',
         desc='네이버 플레이스·쇼핑 리워드와 오퍼월로 실제 사용자의 유입과 참여를 만드는 유에스씨엠 리워드 마케팅. 누적 1,000만 회 이상 캠페인 운영 경험.',
         kw='리워드마케팅,리워드광고,플레이스리워드,쇼핑리워드,오퍼월,네이버플레이스마케팅,네이버쇼핑마케팅',
         h1='<span>리워드</span> 마케팅',
         lead='실제 사용자가 참여하는 리워드 광고로 네이버 플레이스·쇼핑의 유입과 참여 지표를 만듭니다. <br>누적 1,000만 회 이상의 캠페인 운영 경험으로 업종에 맞는 조합을 설계합니다.',
         items=[('플레이스 리워드', '네이버 플레이스로의 유입과 참여형 미션으로 매장 노출에 필요한 지표를 쌓습니다.'),
                ('쇼핑 리워드', '네이버 쇼핑 상품으로의 유입과 참여형 미션을 운영합니다.'),
                ('오퍼월', '다양한 앱·웹에 연동되는 리워드형 오퍼월로 참여 사용자를 확보합니다.')],
         fit=['네이버 플레이스 순위·유입이 정체된 매장', '신규 상품의 초기 유입이 필요한 스마트스토어', '여러 매장·상품을 한 번에 관리해야 하는 대행사'],
         steps=[('상담', '업종·키워드·현재 순위와 목표를 확인합니다.'), ('설계', '상품과 일 진행량, 기간을 조합합니다.'),
                ('집행', '마감 기준으로 매일 분산 집행합니다.'), ('리포트', '진행 현황을 공유하고 다음 진행량을 조정합니다.')],
         faq=[('대행사도 대량으로 접수할 수 있나요?', '네. 약 300곳의 협력 대행사와 거래하고 있으며, 대량 접수와 일괄 관리가 가능합니다.'),
              ('하루에 얼마나 진행할 수 있나요?', '업종과 키워드에 따라 다릅니다. 상담 시 적정 진행량을 안내해 드립니다.')]),
    dict(slug='xiaohongshu', type='샤오홍슈(중국마케팅)', nav='샤오홍슈 왕홍 마케팅',
         title='샤오홍슈 왕홍 마케팅 | 중국 인플루언서(KOL) 섭외 — 유에스씨엠',
         desc='샤오홍슈(小红书) 왕홍 39명 보유, 평균 팔로워 21만. 30일 재업로드 보장으로 중국 소비자에게 브랜드를 알리는 유에스씨엠 샤오홍슈 마케팅.',
         kw='샤오홍슈마케팅,샤오홍슈,왕홍마케팅,중국인플루언서,중국마케팅,小红书,KOL마케팅,외국인관광객마케팅',
         h1='<span>샤오홍슈</span> 왕홍 마케팅',
         lead='중국 소비자가 여행·쇼핑 전에 먼저 찾아보는 샤오홍슈(小红书)에서 <br>검증된 왕홍과 함께 브랜드와 매장을 알립니다.',
         items=[('왕홍 39명 보유', '평균 팔로워 21만, 최대 48만 팔로워의 왕홍 리스트에서 업종에 맞는 계정을 고릅니다.'),
                ('30일 재업로드 보장', '모든 왕홍이 30일 재업로드 보장에 동의했습니다.'),
                ('긴 게시 기간', '영상은 계정에 따라 6개월~영구까지 게시됩니다.')],
         fit=['중국인 관광객 방문이 많은 매장·병원·뷰티숍', '중국 시장에 진출하려는 브랜드', '면세·관광 상권의 매장'],
         steps=[('상담', '업종, 타깃 고객, 희망 일정을 확인합니다.'), ('왕홍 추천', '리스트에서 맞는 왕홍과 레퍼런스 영상을 제안합니다.'),
                ('방문·촬영', '왕홍이 직접 방문해 콘텐츠를 촬영·게시합니다.'), ('리포트', '게시 링크와 반응을 공유합니다.')],
         faq=[('왕홍 리스트를 미리 볼 수 있나요?', '네. 문의 주시면 계정명, 팔로워 수, 레퍼런스 영상이 담긴 리스트를 보내드립니다.'),
              ('비용은 어떻게 되나요?', '왕홍과 일정에 따라 달라 상담 후 안내해 드립니다.')]),
    dict(slug='blog-google', type='네이버블로그', nav='블로그 · 구글 마케팅',
         title='블로그 마케팅 · 구글 마케팅 | 코끼리 블로그 — 유에스씨엠',
         desc='업체의 강점을 녹인 원고로 노출을 만드는 코끼리 블로그(건바이·월보장·브랜드 관리형)와 구글 검색·지도 노출 관리. 유에스씨엠 블로그·구글 마케팅.',
         kw='블로그마케팅,블로그상위노출,브랜드블로그,코끼리블로그,구글마케팅,구글지도마케팅,구글검색노출',
         h1='<span>블로그</span> · 구글 마케팅',
         lead='업체의 강점을 녹인 원고로 블로그 검색 노출을 만들고, <br>구글 검색·지도에서도 브랜드가 보이도록 관리합니다.',
         items=[('코끼리 블로그 · 건바이', '건별로 진행하며, 노출이 24시간 유지되는 것을 기준으로 거래합니다.'),
                ('코끼리 블로그 · 브랜드 관리형', '브랜드명 블로그를 운영하고, 노출이 빠지면 즉시 재발행합니다. 다지역·다키워드 대량 작업, 브랜드당 2~3개 블로그까지 가능합니다.'),
                ('구글 검색·지도 노출', '구글 검색과 구글 지도에서 매장·브랜드 정보가 잘 보이도록 관리합니다.')],
         fit=['네이버 블로그 검색 노출이 필요한 매장·브랜드', '여러 지역·키워드에 한 번에 노출이 필요한 프랜차이즈', '외국인 고객이 구글로 찾아오는 매장'],
         steps=[('상담', '업종, 지역, 목표 키워드를 확인합니다.'), ('원고 기획', '업체의 소구점을 담은 원고를 준비합니다.'),
                ('발행·노출', '최적화 블로그로 발행하고 노출을 확인합니다.'), ('관리', '노출이 빠지면 재발행하고 결과를 공유합니다.')],
         faq=[('어떤 블로그로 발행하나요?', '이웃 5천 명 이상의 최적화 블로그를 사용합니다.'),
              ('노출이 빠지면 어떻게 되나요?', '브랜드 관리형은 노출이 빠지는 즉시 재발행합니다. 건바이는 24시간 노출 유지를 기준으로 진행합니다.')]),
    dict(slug='instagram', type='인스타그램', nav='인스타그램 마케팅',
         title='인스타그램 마케팅 | 계정·게시물 노출 최적화 — 유에스씨엠',
         desc='인스타그램 알고리즘 최적화로 계정 탭과 게시물 노출을 끌어올리는 유에스씨엠 인스타그램 마케팅.',
         kw='인스타그램마케팅,인스타마케팅,인스타그램노출,인스타그램알고리즘,인기게시물,인스타그램광고',
         h1='<span>인스타그램</span> 마케팅',
         lead='인스타그램 알고리즘에 맞춘 운영으로 <br>계정 탭과 게시물이 더 많은 사람에게 보이도록 만듭니다.',
         items=[('알고리즘 최적화', '게시물이 추천·탐색 영역에 노출되도록 반응 지표를 설계합니다.'),
                ('계정 탭 노출', '검색과 계정 탭에서 브랜드 계정이 잘 보이도록 관리합니다.'),
                ('게시물 노출', '핵심 게시물의 조회와 도달을 끌어올립니다.')],
         fit=['신규 개설했거나 반응이 정체된 브랜드 계정', '신상품·이벤트를 빠르게 알려야 하는 브랜드', '인스타 유입이 중요한 매장'],
         steps=[('상담', '계정 상태와 목표를 확인합니다.'), ('설계', '게시물별 진행량과 일정을 정합니다.'),
                ('집행', '알고리즘에 맞춰 단계적으로 진행합니다.'), ('리포트', '노출 변화를 공유하고 다음 운영을 제안합니다.')],
         faq=[('어떤 계정이 진행 가능한가요?', '계정 상태와 업종에 따라 다르며, 상담 시 진행 가능 여부를 먼저 확인해 드립니다.'),
              ('효과는 언제부터 보이나요?', '진행 규모와 계정 상태에 따라 차이가 있어, 상담 시 예상 일정을 함께 안내해 드립니다.')]),
    dict(slug='coupang', type='쿠팡', nav='쿠팡 마케팅',
         title='쿠팡 마케팅 | 쿠팡 트래픽 · 키워드 상위노출 — 유에스씨엠',
         desc='쿠팡 상품 유입 트래픽과 키워드 상위노출로 판매를 키우는 유에스씨엠 쿠팡 마케팅.',
         kw='쿠팡마케팅,쿠팡광고,쿠팡상위노출,쿠팡트래픽,쿠팡키워드,쿠팡판매',
         h1='<span>쿠팡</span> 마케팅',
         lead='쿠팡 상품으로의 유입 트래픽과 키워드 상위노출로 <br>검색에서 보이는 상품, 팔리는 상품을 만듭니다.',
         items=[('쿠팡 트래픽', '상품 페이지로 실제 유입을 만들어 상품 지표를 쌓습니다.'),
                ('키워드 상위노출', '핵심 검색 키워드에서 상품이 위로 올라가도록 진행합니다.'),
                ('상품 링크로 간편 접수', '쿠팡 상품 링크만 있으면 바로 접수할 수 있습니다.')],
         fit=['쿠팡에 새로 상품을 올린 판매자', '경쟁 키워드에서 순위가 밀린 상품', '여러 상품을 한 번에 관리하는 대행사'],
         steps=[('상담', '상품과 목표 키워드를 확인합니다.'), ('설계', '키워드별 진행량과 기간을 정합니다.'),
                ('집행', '매일 분산 집행합니다.'), ('리포트', '순위 변화를 공유합니다.')],
         faq=[('어떻게 접수하나요?', '쿠팡 상품 링크와 목표 키워드를 알려주시면 됩니다.'),
              ('대량 접수가 가능한가요?', '네. 대행사 대량 접수도 가능합니다.')]),
    dict(slug='solution', type='맞춤 솔루션', nav='맞춤 솔루션',
         title='맞춤 솔루션 | 플레이스 DB 추출기 · 마케팅 UI 제작 — 유에스씨엠',
         desc='플레이스 DB 추출기 임대와 마케팅 업무용 UI 맞춤 제작. 마케팅 실행사가 직접 쓰며 만든 도구를 제공합니다.',
         kw='플레이스DB추출기,DB추출기,마케팅UI,마케팅자동화,마케팅솔루션,광고접수사이트',
         h1='<span>맞춤</span> 솔루션',
         lead='매일 대량의 캠페인을 직접 집행하며 만든 도구를 <br>필요한 업체에 맞게 제공합니다.',
         items=[('플레이스 DB 추출기 임대', '네이버 플레이스에서 영업에 필요한 업체 정보를 모아 주는 추출기를 임대합니다.'),
                ('마케팅 UI 맞춤 제작', '접수·관리·정산처럼 반복되는 마케팅 업무를 화면 하나로 처리하는 UI를 만들어 드립니다.'),
                ('운영 자동화 상담', '반복 업무를 자동화할 수 있는지 함께 검토합니다.')],
         fit=['영업 대상 업체 목록이 필요한 대행사', '광고 접수·관리를 엑셀로 하고 있는 팀', '반복 업무를 줄이고 싶은 마케팅 회사'],
         steps=[('상담', '지금 업무 방식과 필요한 기능을 확인합니다.'), ('제안', '임대 또는 맞춤 제작 범위를 정합니다.'),
                ('제작·세팅', '도구를 세팅하거나 화면을 만듭니다.'), ('운영 지원', '사용 방법을 안내하고 개선합니다.')],
         faq=[('맞춤 제작 기간은 얼마나 걸리나요?', '기능 범위에 따라 다르며 상담 후 일정을 안내해 드립니다.'),
              ('추출기는 어떻게 이용하나요?', '임대 방식으로 제공합니다. 자세한 조건은 문의해 주세요.')]),
]


def esc(s):
    return html.escape(s, quote=True)


def build(sv):
    url = f"{SITE}/{sv['slug']}"
    h = head
    h = re.sub(r'<title>.*?</title>', f"<title>{esc(sv['title'])}</title>", h)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(sv["desc"])}">', h)
    h = re.sub(r'<meta name="keywords" content="[^"]*">', f'<meta name="keywords" content="유에스씨엠,USCM,{esc(sv["kw"])}">', h)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', h)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(sv["title"])}">', h)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(sv["desc"])}">', h)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', h)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', h, flags=re.S)
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": sv['nav'], "serviceType": sv['nav'],
         "description": sv['desc'], "url": url, "areaServed": "KR",
         "provider": {"@type": "Organization", "name": "주식회사 유에스씨엠", "url": SITE + "/"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": sv['nav'], "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sv['faq']]},
    ]
    h += ''.join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in ld)

    hdr = header_block.replace(' class="active"', '')
    cards = ''.join(f'<div class="h-svc s-item" data-aos="fade-up"><span class="h-svc-no">{i+1:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
                    for i, (t, d) in enumerate(sv['items']))
    fit = ''.join(f'<li data-aos="fade-up">{esc(x)}</li>' for x in sv['fit'])
    steps = ''.join(f'<li class="h-step" data-aos="fade-up"><span>STEP {i+1:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></li>'
                    for i, (t, d) in enumerate(sv['steps']))
    faq = ''.join(f'<div class="faq-item"><button class="faq-question" type="button" aria-expanded="false">{esc(q)}<span>+</span></button><div class="faq-answer">{esc(a)}</div></div>'
                  for q, a in sv['faq'])
    others = ''.join(f'<a href="/{o["slug"]}">{esc(o["nav"])}</a>' for o in SERVICES if o['slug'] != sv['slug'])
    cta = f"/contact?type={html.escape(sv['type'], quote=True)}"
    main = f'''<main>
  <section class="promotion about svc-hero">
    {flow}
    <div class="promotion-wrapper">
      <div class="p-text">
        <p class="svc-eyebrow" data-aos="fade-in">USCM SERVICE</p>
        <h1 class="p-title" data-aos="fade-in">{sv['h1']}</h1>
        <p data-aos="fade-down" data-aos-delay="600">{sv['lead']}</p>
        <a class="ctaBtn svc-cta" href="{cta}" data-aos="fade-up" data-aos-delay="900">상담 문의하기</a>
      </div>
    </div>
  </section>
  <section class="article h-sec">
    <div class="article-wrapper">
      <div class="ab1-title" data-aos="fade-up"><p>What we offer</p><h2 class="h-title">상품 구성</h2></div>
      <div class="h-svc-grid s-grid">{cards}</div>
    </div>
  </section>
  <section class="article h-sec">
    <div class="article-wrapper">
      <div class="ab1-title" data-aos="fade-up"><p>For you</p><h2 class="h-title">이런 분께 맞습니다</h2></div>
      <ul class="s-fit">{fit}</ul>
    </div>
  </section>
  <section class="article h-sec">
    <div class="article-wrapper">
      <div class="ab1-title" data-aos="fade-up"><p>How we work</p><h2 class="h-title">진행 방식</h2></div>
      <ol class="h-steps">{steps}</ol>
    </div>
  </section>
  <section class="article h-sec">
    <div class="article-wrapper">
      <div class="ab1-title" data-aos="fade-up"><p>FAQ</p><h2 class="h-title">자주 묻는 질문</h2></div>
      <div class="s-faq">{faq}</div>
    </div>
  </section>
  <section class="article ab3 h-sec">
    <div class="article-wrapper">
      <div class="ab3-box" data-aos="fade-up">
        <p>{esc(sv['nav'])}, 우리 업체에 맞을지 궁금하신가요?<br>목표만 알려주시면 맞는 조합을 제안드립니다.</p>
        <a class="ctaBtn" href="{cta}">문의하기</a>
      </div>
    </div>
  </section>
</main>
'''
    out = h + '</head>\n<body class="page-about page-service">' + hdr + main + footer_block
    out = out.replace('/js/site.js?v=20261209', f'/js/site.js?v={VER}')
    open(f"{sv['slug']}.html", 'w', encoding='utf-8').write(out)
    return sv['slug']


if __name__ == '__main__':
    print([build(s) for s in SERVICES])
