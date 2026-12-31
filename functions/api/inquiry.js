// 홈페이지 문의 접수 (Cloudflare Pages Function)  POST /api/inquiry
// 1) 사내전산 문의함(Supabase RPC inquiry_submit)에 저장
// 2) FormSubmit으로 ceo@uscm.co.kr 메일 발송 (사본 주소는 환경변수 NOTIFY_CC — 코드·브라우저에 노출 안 됨)
// 둘 중 하나라도 성공하면 접수 성공으로 응답한다.

const SUPABASE_URL = 'https://rvspjihqafdbnylwnyuu.supabase.co';
// 공개 anon 키 — inquiry_submit 함수만 호출 가능
const SUPABASE_ANON = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJ2c3BqaWhxYWZkYm55bHdueXV1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTI1NDk0MDIsImV4cCI6MjEwODEyNTQwMn0.oeCb6gkwG7S8_NbnMaX6TtRJD0_Z7pSlzaqV3G0TOGA';
const MAIL_TO = 'ceo@uscm.co.kr';
const SITE = 'https://www.uscm.co.kr';

const json = (obj, status = 200) => new Response(JSON.stringify(obj), {
  status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }
});
const clip = (v, n) => String(v == null ? '' : v).trim().slice(0, n);

// 유입 정보: 허용한 키만, 길이 제한
const SRC_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'gbraid', 'wbraid',
  'n_media', 'n_query', 'n_keyword', 'n_keyword_id', 'n_campaign_type', 'n_ad_group', 'n_ad', 'n_rank', 'NaPm',
  'landing', 'referrer', 'first_at'];
function cleanSource(src) {
  const out = {};
  if (src && typeof src === 'object') {
    for (const k of SRC_KEYS) if (src[k]) out[k] = clip(src[k], 500);
  }
  return out;
}

async function saveToOffice(d, source) {
  const call = (body) => fetch(`${SUPABASE_URL}/rest/v1/rpc/inquiry_submit`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', apikey: SUPABASE_ANON, Authorization: `Bearer ${SUPABASE_ANON}` },
    body: JSON.stringify(body)
  });
  const base = { p_kind: d.kind, p_name: d.name, p_phone: d.phone, p_email: d.email, p_message: d.message, p_hp: null };
  try {
    // 사내전산 DB에 p_source(jsonb) 칸이 생기기 전에는 유입 정보 없이 저장
    let r = await call({ ...base, p_source: source });
    if (!r.ok && (r.status === 404 || r.status === 400)) r = await call(base);
    return r.ok;
  } catch (e) { return false; }
}

async function sendMail(d, source, env) {
  const srcLine = Object.keys(source).length
    ? Object.entries(source).map(([k, v]) => `${k}=${v}`).join(' | ') : '(정보 없음)';
  const payload = {
    _subject: `[USCM 홈페이지 문의] ${d.kind} / ${d.name}`,
    _template: 'table',
    _replyto: d.email,
    '문의구분': d.kind, '이름': d.name, '연락처': d.phone, '이메일': d.email, '문의내용': d.message,
    '유입경로': srcLine,
    '접수페이지': `${SITE}/contact`
  };
  if (env.NOTIFY_CC) payload._cc = env.NOTIFY_CC;
  try {
    const r = await fetch(`https://formsubmit.co/ajax/${MAIL_TO}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json', Accept: 'application/json',
        // FormSubmit은 보낸 페이지 주소로 폼을 구분한다 → 활성화된 www 문의 페이지로 고정
        Origin: SITE, Referer: `${SITE}/contact`
      },
      body: JSON.stringify(payload)
    });
    const t = await r.text();
    let j = {}; try { j = JSON.parse(t); } catch (e) {}
    const ok = r.ok && String(j.success) !== 'false';
    return { ok, why: ok ? '' : `${r.status} ${(j.message || t).slice(0, 160)}` };
  } catch (e) { return { ok: false, why: String(e).slice(0, 160) }; }
}

export async function onRequestPost({ request, env }) {
  let body;
  try { body = await request.json(); } catch (e) { return json({ ok: false, error: 'bad_request' }, 400); }

  if (body.hp) return json({ ok: true }); // 스팸 봇: 조용히 무시

  const d = {
    kind: clip(body.kind, 50), name: clip(body.name, 50), phone: clip(body.phone, 50),
    email: clip(body.email, 120), message: clip(body.message, 5000)
  };
  if (!d.kind || !d.name || !d.phone || !d.email || !d.message) return json({ ok: false, error: 'missing' }, 400);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.email)) return json({ ok: false, error: 'email' }, 400);

  const source = cleanSource(body.source);
  const [office, m] = await Promise.all([saveToOffice(d, source), sendMail(d, source, env)]);
  const mail = m.ok;
  return json({ ok: office || mail, office, mail, mail_note: m.why || undefined }, office || mail ? 200 : 502);
}

export function onRequest() {
  return json({ ok: false, error: 'method' }, 405);
}
