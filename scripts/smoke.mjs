/**
 * Production smoke for resume-scan.com — validates the live static site
 * after every deploy. Fails loudly on any regression a visitor would hit:
 * broken pages, dead nav/CTA links, missing assets, stale content.
 *
 * Usage: node scripts/smoke.mjs [baseUrl]   (default https://resume-scan.com)
 */
const base = (process.argv[2] ?? 'https://resume-scan.com').replace(/\/$/, '');

let failures = 0;
function check(name, ok, detail = '') {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? ` — ${detail}` : ''}`);
  if (!ok) failures += 1;
}

async function fetchText(url) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), 10000);
  try {
    const res = await fetch(url, { signal: ctrl.signal, redirect: 'follow', headers: { 'user-agent': 'Mozilla/5.0 (compatible; resume-scan-smoke/1.0)' } });
    return { status: res.status, text: await res.text(), finalUrl: res.url };
  } catch (e) {
    return { status: 0, text: '', error: String(e) };
  } finally {
    clearTimeout(timer);
  }
}

const PAGES = ['/', '/compare-jobsuit.html'];

// 1. every page loads with expected content
for (const page of PAGES) {
  const r = await fetchText(base + page);
  check(`GET ${page} → 200`, r.status === 200, `got ${r.status}`);
  if (r.status === 200) {
    check(`${page} has <title>`, /<title>[^<]+<\/title>/.test(r.text));
    check(`${page} brands resume-scan`, r.text.toLowerCase().includes('resume-scan'));
  }
}

// 2. every internal page link + asset reference resolves
const home = await fetchText(base + '/');
const hrefs = [...home.text.matchAll(/(?:href|src)="([^"#]+)"/g)].map((m) => m[1]);
const internal = hrefs.filter((h) => h.startsWith('/') && !h.startsWith('//'));
for (const link of [...new Set(internal)]) {
  const r = await fetchText(base + link);
  check(`internal ${link} → 200`, r.status === 200, `got ${r.status}`);
}

// 3. hosted-app entry points are wired (the product front door)
const ctas = hrefs.filter((h) => h.includes('app.resume-scan.com'));
check('at least one hosted-app CTA present', ctas.length > 0, `${ctas.length} found`);
for (const cta of [...new Set(ctas)]) {
  const r = await fetchText(cta);
  check(`CTA ${cta} reachable`, [200, 301, 302].includes(r.status), `got ${r.status}`);
}

// 4. SEO plumbing
for (const file of ['/robots.txt', '/sitemap.xml']) {
  const r = await fetchText(base + file);
  check(`${file} → 200`, r.status === 200, `got ${r.status}`);
}
const sitemap = await fetchText(base + '/sitemap.xml');
check('sitemap lists the homepage', sitemap.text.includes('resume-scan.com'));

// 5. no stale hardcoded release versions in CTAs (regressed twice manually)
check('no stale "Download vX.Y.Z" hardcode', !/Download v\d+\.\d+\.\d+/.test(home.text));

if (failures > 0) {
  console.error(`\n${failures} smoke check(s) failed`);
  process.exit(1);
}
console.log('\nall smoke checks passed');
