"""generate seo content pages with the shared resume-scan chrome.
usage: python3 scripts/pagegen.py  — regenerates every page defined in PAGES.
edit the PAGES dict to add pages; run once, commit all."""
import json

def render(slug, title, desc, keywords, h1, sub, body_html, faq=None):
    faq_schema = ''
    faq_html = ''
    if faq:
        faq_schema = '<script type="application/ld+json">\n' + json.dumps({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq],
        }) + '\n</script>\n'
        faq_html = '<section><div class="wrap"><h2>Frequently asked questions</h2><div class="faq-list">' + ''.join(
            f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</div></div></section>'
    return HEAD.format(
        slug=slug, title=title, desc=desc, keywords=keywords,
        faq_schema=faq_schema) + BODY.format(
        h1=h1, sub=sub, body_html=body_html, faq_html=faq_html)

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<meta name="keywords" content="{keywords}" />
<link rel="canonical" href="https://resume-scan.com/{slug}" />
<meta property="og:type" content="website" />
<meta property="og:url" content="https://resume-scan.com/{slug}" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:image" content="https://resume-scan.com/assets/og-card.png" />
<meta property="og:site_name" content="resume-scan" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{title}" />
<meta name="twitter:description" content="{desc}" />
<meta name="twitter:image" content="https://resume-scan.com/assets/og-card.png" />
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg" />
{faq_schema}<style>
  :root {{ --blue: #0052CC; --blue-dark: #0747A6; --ink: #0F172A; --mut: #475569; --line: #E2E8F0; --bg: #F8FAFC; --green: #047857; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif; color: var(--ink); background: var(--bg); line-height: 1.5; }}
  img, video {{ max-width: 100%; height: auto; }}
  .wrap {{ max-width: 860px; margin: 0 auto; padding: 0 24px; }}
  nav {{ display: flex; align-items: center; justify-content: space-between; padding: 18px 0; max-width: 1080px; margin: 0 auto; padding-left: 24px; padding-right: 24px; }}
  nav .brand {{ display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 18px; text-decoration: none; color: var(--ink); }}
  nav .brand img {{ width: 28px; height: 28px; }}
  nav .links a {{ margin-left: 22px; color: var(--mut); text-decoration: none; font-size: 14px; font-weight: 500; }}
  nav .links a.btn {{ color: #fff; background: var(--blue); padding: 9px 18px; border-radius: 8px; margin-left: 18px; }}
  .btn {{ display: inline-block; background: var(--blue); color: #fff; padding: 14px 32px; border-radius: 10px; text-decoration: none; font-weight: 600; font-size: 16px; }}
  .btn:hover {{ background: var(--blue-dark); }}
  .btn.ghost {{ background: transparent; color: var(--blue); border: 1.5px solid var(--blue); }}
  .hero {{ padding: 64px 0 40px; }}
  .hero h1 {{ font-size: 42px; line-height: 1.15; letter-spacing: -0.02em; margin-bottom: 18px; }}
  .hero p.sub {{ font-size: 18px; color: var(--mut); max-width: 680px; }}
  section {{ padding: 36px 0; }}
  h2 {{ font-size: 27px; letter-spacing: -0.01em; margin-bottom: 14px; }}
  h3 {{ font-size: 18px; margin: 26px 0 8px; }}
  p {{ margin-bottom: 14px; color: var(--mut); font-size: 15.5px; line-height: 1.65; }}
  ul {{ margin: 0 0 14px 20px; color: var(--mut); font-size: 15.5px; line-height: 1.65; }}
  li {{ margin-bottom: 6px; }}
  .cta-band {{ background: var(--ink); color: #fff; border-radius: 16px; padding: 40px; text-align: center; margin: 40px 0; }}
  .cta-band p {{ color: #94A3B8; }}
  .cta-band .btn {{ margin-top: 10px; }}
  strong {{ color: var(--ink); }}
  .faq-list {{ max-width: 760px; }}
  .faq-item {{ border: 1px solid var(--line); border-radius: 10px; background: #fff; margin-bottom: 10px; }}
  .faq-item summary {{ cursor: pointer; padding: 16px 20px; font-weight: 600; font-size: 15px; list-style: none; min-height: 44px; }}
  .faq-item p {{ padding: 0 20px 16px; font-size: 14.5px; }}
  table.cmp {{ width: 100%; border-collapse: collapse; font-size: 14.5px; margin: 18px 0; }}
  table.cmp th, table.cmp td {{ text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--line); }}
  table.cmp th {{ font-size: 12px; text-transform: uppercase; letter-spacing: .06em; color: var(--mut); }}
  td.y {{ color: var(--green); font-weight: 600; }}
  td.n {{ color: #94A3B8; }}
  .cmp-wrap {{ overflow-x: auto; -webkit-overflow-scrolling: touch; }}
  footer {{ border-top: 1px solid var(--line); padding: 34px 0; color: var(--mut); font-size: 13.5px; text-align: center; }}
  footer a {{ color: var(--blue); text-decoration: none; }}
  @media (max-width: 800px) {{
    .hero h1 {{ font-size: 32px; }}
    .hero {{ padding: 44px 0 28px; }}
    nav .links a:not(.btn) {{ display: none; }}
    .wrap {{ padding: 0 16px; }}
    .cta-band {{ padding: 28px 20px; }}
    footer a {{ display: inline-block; padding: 8px 4px; }}
    table.cmp {{ min-width: 520px; }}
  }}
</style>
</head>
<body>
<nav>
  <a class="brand" href="/"><img src="assets/resume-scan-logo.svg" alt="resume-scan logo" />resume-scan</a>
  <div class="links">
    <a href="/">Home</a>
    <a href="/compare-jobsuit.html">Compare</a>
    <a href="https://github.com/badruprasanth8/resume-scan">GitHub</a>
    <a class="btn" href="https://app.resume-scan.com/signup">Try hosted</a>
  </div>
</nav>
<main>
'''

BODY = '''  <div class="wrap">
    <div class="hero">
      <h1>{h1}</h1>
      <p class="sub">{sub}</p>
    </div>
{body_html}
  </div>
  {faq_html}
  <div class="wrap">
    <div class="cta-band">
      <h2 style="color:#fff">Try it yourself</h2>
      <p>Free and open-source — desktop app or hosted workspace. Five minutes to your first honest result.</p>
      <a class="btn" href="https://app.resume-scan.com/signup">Start free</a>
    </div>
  </div>
</main>
<footer>
  <div class="wrap">
    <a href="/">resume-scan</a> — open-source, local-first. ·
    <a href="https://github.com/badruprasanth8/resume-scan">GitHub</a> ·
    <a href="/privacy.html">Privacy</a> ·
    <a href="/terms.html">Terms</a>
    <div style="margin-top:14px;font-size:13px;color:#64748B">
      <strong style="color:#0F172A">Guides:</strong>
      <a href="/ats-resume-checker.html">ATS resume checker</a> ·
      <a href="/ats-resume-checker-india.html">ATS checker for India</a> ·
      <a href="/ai-resume-tailoring.html">AI resume tailoring</a> ·
      <a href="/open-source-resume-builder.html">Open-source resume builder</a> ·
      <a href="/resume-templates.html">50 templates</a> ·
      <a href="/resume-scanner.html">Resume scanner</a> ·
      <a href="/candidate-matching-software.html">Candidate matching</a> ·
      <a href="/how-ats-parsing-works.html">How ATS parsing works</a> ·
      <a href="/why-resumes-get-rejected.html">Why resumes get rejected</a> ·
      <a href="/compare-teal.html">vs Teal</a> ·
      <a href="/compare-rezi.html">vs Rezi</a> ·
      <a href="/compare-jobscan.html">vs Jobscan</a> ·
      <a href="/compare-zety.html">vs Zety</a>
    </div>
  </div>
</footer>
</body>
</html>'''

def write(slug, **kw):
    open(slug, 'w').write(render(slug, **kw))
    print(slug, 'written')
