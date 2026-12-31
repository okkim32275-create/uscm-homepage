/* USCM 방문·전환 추적 (GA4 · 구글광고 · 네이버) + 첫 유입 경로 저장
 * 아래 TRACK 값만 채우면 동작한다. 비어 있는 항목은 불러오지 않는다.
 */
(function () {
  'use strict';
  var TRACK = {
    ga4: 'G-BRDT445TQZ',        // GA4 측정 ID (속성: USCM 홈페이지, okkim32275@gmail.com)
    ads: 'AW-18199446554',      // 구글광고 계정 태그
    adsLeadLabel: 'Yf0RCISLjNkdEJqIluZD',           // 구글광고 '홈페이지 문의' 전환 라벨 (AW-…/여기 부분)
    naverWa: ''                 // 네이버 프리미엄 로그분석 공통키 (s_로 시작)
  };

  /* ---------- 구글 태그 (GA4 + 구글광고) ---------- */
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  var tagId = TRACK.ga4 || TRACK.ads;
  if (tagId) {
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + tagId;
    document.head.appendChild(s);
    gtag('js', new Date());
    if (TRACK.ga4) gtag('config', TRACK.ga4);
    if (TRACK.ads) gtag('config', TRACK.ads);
  }

  /* ---------- 네이버 공통 스크립트 ---------- */
  if (TRACK.naverWa) {
    window.wcs_add = window.wcs_add || {};
    window.wcs_add.wa = TRACK.naverWa;
    window._nasa = window._nasa || {};
    var n = document.createElement('script');
    n.async = true;
    n.src = 'https://wcs.naver.net/wcslog.js';
    n.onload = function () {
      if (window.wcs) { try { wcs.inflow('uscm.co.kr'); } catch (e) {} }
      if (window.wcs_do) { try { wcs_do(window._nasa); } catch (e) {} }
    };
    document.head.appendChild(n);
  }

  /* ---------- 첫 유입 경로 저장 (처음 들어온 광고·검색 정보) ---------- */
  var KEY = 'uscm_first_touch';
  var PARAMS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content',
    'gclid', 'gbraid', 'wbraid',
    'n_media', 'n_query', 'n_keyword', 'n_keyword_id', 'n_campaign_type', 'n_ad_group', 'n_ad', 'n_rank', 'NaPm'];

  function store() {
    try { return window.localStorage; } catch (e) { return null; }
  }
  function readFirst() {
    var ls = store(); if (!ls) return null;
    try {
      var d = JSON.parse(ls.getItem(KEY) || 'null');
      // 90일 지난 첫 유입 기록은 새로 받는다
      if (d && d.first_at && (Date.now() - Date.parse(d.first_at)) > 90 * 864e5) return null;
      return d;
    } catch (e) { return null; }
  }
  function capture() {
    var ls = store(); if (!ls || readFirst()) return;
    var q = new URLSearchParams(location.search), data = {}, has = false;
    PARAMS.forEach(function (k) {
      var v = q.get(k);
      if (v) { data[k] = v.slice(0, 300); has = true; }
    });
    var ref = document.referrer || '';
    var external = ref && ref.indexOf(location.host) === -1;
    data.landing = (location.pathname + location.search).slice(0, 500);
    data.referrer = external ? ref.slice(0, 500) : '';
    data.first_at = new Date().toISOString();
    try { ls.setItem(KEY, JSON.stringify(data)); } catch (e) {}
  }
  capture();

  /* ---------- 외부에서 쓰는 함수 ---------- */
  window.uscmTrack = {
    attribution: function () { return readFirst() || {}; },
    lead: function (kind) {
      try {
        if (TRACK.ga4) gtag('event', 'generate_lead', { form_name: 'contact', inquiry_kind: kind || '' });
        if (TRACK.ads && TRACK.adsLeadLabel) gtag('event', 'conversion', { send_to: TRACK.ads + '/' + TRACK.adsLeadLabel });
      } catch (e) {}
      try {
        if (TRACK.naverWa && window.wcs && wcs.trans) { var _conv = { type: 'lead' }; wcs.trans(_conv); }
      } catch (e) {}
    }
  };
})();
