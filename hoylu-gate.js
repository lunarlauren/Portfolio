// Password gate for /hoylu/. The password is the Worker secret HOYLU_PASSWORD
// (set it in Cloudflare: Workers & Pages > portfolio > Settings > Variables and
// Secrets). A correct password sets a signed cookie for /hoylu that lasts 30
// days; changing the secret signs everyone out. With no secret set the page
// stays locked.
const enc = new TextEncoder();
const DAYS = 30;
const NAME = 'hoylu_pass';

async function sign(secret, value) {
  const k = await crypto.subtle.importKey('raw', enc.encode('hoylu-gate|' + secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return Array.from(new Uint8Array(await crypto.subtle.sign('HMAC', k, enc.encode(value))), b => b.toString(16).padStart(2, '0')).join('');
}
function equal(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
  let n = 0;
  for (let i = 0; i < a.length; i++) n |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return n === 0;
}
const noStore = { 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex, nofollow, noarchive', 'X-Content-Type-Options': 'nosniff' };

function page(message, status) {
  const note = message ? `<p class="err" role="alert">${message}</p>` : '';
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Password required</title>
<style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;background:#1f2233;color:#eef0f8;font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;padding:24px}
form{width:100%;max-width:360px;background:#262a3d;border:1px solid #3a3f58;border-radius:14px;padding:28px}
h1{font-size:20px;margin:0 0 6px}p{margin:0 0 18px;color:#b6b9cc;font-size:15px}
label{display:block;font-size:14px;margin-bottom:6px}
input{width:100%;font:inherit;padding:11px 12px;border-radius:8px;border:1px solid #4a5070;background:#17171d;color:#fff}
input:focus{outline:2px solid #6082fa;outline-offset:1px}
button{margin-top:14px;width:100%;font:inherit;font-weight:600;padding:11px;border:0;border-radius:8px;background:#3ddc84;color:#10131f;cursor:pointer}
button:focus-visible{outline:2px solid #fff;outline-offset:2px}
.err{color:#ffb4a0;margin:12px 0 0}
</style></head><body><form method="post" action="/hoylu/login">
<h1>Password required</h1><p>This page is private. Enter the password to view it.</p>
<label for="pw">Password</label><input id="pw" name="password" type="password" autocomplete="current-password" required autofocus>
<button type="submit">View page</button>${note}</form></body></html>`;
  return new Response(html, { status, headers: { ...noStore, 'Content-Type': 'text/html; charset=utf-8' } });
}

async function tooMany(request, env) {
  // Up to 8 wrong tries per address per 15 minutes, when the analytics database is bound.
  const db = env.ANALYTICS_DB;
  if (!db) return false;
  const id = 'hoylu:' + await sign(env.HOYLU_PASSWORD, request.headers.get('CF-Connecting-IP') || 'unknown');
  const now = Date.now();
  try {
    await db.prepare('INSERT INTO login_attempts(id,window,count) VALUES(?,?,1) ON CONFLICT(id) DO UPDATE SET count=CASE WHEN window<? THEN 1 ELSE count+1 END,window=CASE WHEN window<? THEN excluded.window ELSE window END').bind(id, now, now - 900000, now - 900000).run();
    const row = await db.prepare('SELECT count FROM login_attempts WHERE id=?').bind(id).first();
    return row && row.count > 8;
  } catch { return false; }
}

// Returns a Response when the request must stop at the gate, or null to let it through.
export async function hoyluGate(request, env) {
  const url = new URL(request.url);
  const secret = env.HOYLU_PASSWORD;
  if (!secret) return page('This page is locked until its password is set up.', 503);

  if (url.pathname === '/hoylu/login') {
    if (request.method !== 'POST') return Response.redirect(new URL('/hoylu/', url).href, 303);
    if (request.headers.get('Origin') && request.headers.get('Origin') !== url.origin) return page('', 403);
    if (await tooMany(request, env)) return page('Too many tries. Try again in 15 minutes.', 429);
    let password = '';
    try { password = String((await request.formData()).get('password') || ''); } catch {}
    if (!equal(await sign(secret, password), await sign(secret, secret))) return page('That password is not right.', 401);
    const exp = String(Date.now() + DAYS * 86400000);
    return new Response(null, { status: 303, headers: { ...noStore, Location: '/hoylu/', 'Set-Cookie': `${NAME}=${exp}.${await sign(secret, exp)}; Path=/hoylu; HttpOnly; Secure; SameSite=Lax; Max-Age=${DAYS * 86400}` } });
  }

  const v = (request.headers.get('Cookie') || '').match(new RegExp('(?:^|;\\s*)' + NAME + '=([^;]+)'))?.[1];
  if (v) {
    const [exp, sig] = v.split('.');
    if (Number(exp) > Date.now() && equal(sig, await sign(secret, exp))) return null;
  }
  return page('', 401);
}
