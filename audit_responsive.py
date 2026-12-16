"""Responsive audit: overflow, tiny text (incl. SVG effective size), tap targets, layout, nav behaviour across widths."""
import threading, http.server, functools, sys, json
from playwright.sync_api import sync_playwright
D = sys.argv[1] if len(sys.argv) > 1 else "dist"
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(*a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8781), functools.partial(Q, directory=D)); threading.Thread(target=srv.serve_forever, daemon=True).start()
U = "http://127.0.0.1:8781"
WIDTHS = [320, 360, 375, 390, 412, 430, 480, 600, 768, 820, 900, 1024, 1180, 1280, 1440, 1920, 2560]
PAGES = ["", "roadmap/", "get-started/", "privacy/", "terms/", "disclaimer/"]
JS = """() => {
 const out = {overflow: document.documentElement.scrollWidth - innerWidth, wide: [], tiny: [], taps: [], svgtiny: []};
 const vw = innerWidth;
 document.querySelectorAll('main *, header *, footer *').forEach(e => {
   const r = e.getBoundingClientRect(); if (!r.width) return;
   if (e.closest('.tw') ) return;
   if (r.right > vw + 1 || r.left < -1) out.wide.push(e.tagName + '.' + (e.className.baseVal ?? e.className) + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
 });
 document.querySelectorAll('p,li,td,th,summary,a,button,span,h1,h2,h3,figcaption,label').forEach(e => {
   if (!e.childNodes.length || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
   const cs = getComputedStyle(e), fs = parseFloat(cs.fontSize);
   if (e.closest('svg')) return;
   if (fs < 12 && cs.display !== 'none' && e.getBoundingClientRect().width) out.tiny.push(e.tagName + ' ' + fs + 'px "' + e.textContent.trim().slice(0, 30) + '"');
 });
 document.querySelectorAll('svg[role=img]').forEach(s => {
   const r = s.getBoundingClientRect(); if (!r.width) return; const k = r.width / s.viewBox.baseVal.width;
   s.querySelectorAll('text').forEach(t => { const fs = parseFloat(getComputedStyle(t).fontSize) * k; out.svgtiny.push(Math.round(fs * 10) / 10); });
 });
 if (vw <= 900) document.querySelectorAll('nav a, button, summary, .btn, footer a, .socials a').forEach(e => {
   const r = e.getBoundingClientRect(); if (!r.width || getComputedStyle(e).visibility === 'hidden' || e.closest('nav') && getComputedStyle(e.closest('nav')).display === 'none') return;
   if (r.height < 44 || r.width < 44) out.taps.push(e.tagName + ' "' + (e.textContent.trim() || e.getAttribute('aria-label') || '').slice(0, 22) + '" ' + Math.round(r.width) + 'x' + Math.round(r.height));
 });
 return out; }"""
rep = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in WIDTHS:
        pg = b.new_page(viewport={"width": w, "height": 800}, reduced_motion="reduce"); issues = {"overflow": set(), "wide": set(), "tiny": set(), "taps": set(), "svgmin": 99}
        for s in PAGES:
            pg.goto(f"{U}/{s}"); pg.wait_for_timeout(120); o = pg.evaluate(JS)
            if o["overflow"] > 0: issues["overflow"].add(f"/{s} +{o['overflow']}px")
            issues["wide"] |= set(o["wide"]); issues["tiny"] |= set(o["tiny"]); issues["taps"] |= set(o["taps"])
            if o["svgtiny"]: issues["svgmin"] = min(issues["svgmin"], min(o["svgtiny"]))
        rep[w] = issues; pg.close()
    b.close()
bad = 0
for w, i in rep.items():
    line = f"{w:>5}px  overflow={sorted(i['overflow']) or 'none'}  wide={len(i['wide'])}  tiny={len(i['tiny'])}  taps<44={len(i['taps'])}  min-diagram-text={i['svgmin'] if i['svgmin'] < 99 else 'n/a'}px"
    print(line)
    bad += bool(i["overflow"]) + (i["svgmin"] < 99 and i["svgmin"] < 10)
for w in (320, 390, 768):
    i = rep[w]
    for k in ("wide", "tiny", "taps"):
        for x in sorted(i[k])[:6]: print(f"   [{w}] {k}: {x}")
print("RESPONSIVE ISSUES:", bad)
