"""Acceptance audit for the Zecto AI marketing site. Run after build:  python3 audit.py"""
import threading, http.server, functools, re, os, glob, sys
from playwright.sync_api import sync_playwright
from PIL import Image
D = "dist"; fails = []; passes = []
def check(ok, msg): (passes if ok else fails).append(msg)
import json
VJ = json.load(open("vercel.json")); hdr = {}
for rule in VJ["headers"]:
    if rule["source"] == "/(.*)":
        for h_ in rule["headers"]: hdr[h_["key"]] = h_["value"]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a): pass
    def end_headers(self):
        for k, v in hdr.items(): self.send_header(k, v)
        super().end_headers()
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8773), functools.partial(H, directory=D)); threading.Thread(target=srv.serve_forever, daemon=True).start()
U = "http://127.0.0.1:8773"; rd = lambda p: open(p, encoding="utf8").read()
def text(h): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", "", h, flags=re.S))).strip()
pages = {"home": D + "/index.html", "roadmap": D + "/roadmap/index.html", "get-started": D + "/get-started/index.html", "privacy": D + "/privacy/index.html", "terms": D + "/terms/index.html", "disclaimer": D + "/disclaimer/index.html"}
H_ = {k: rd(v) for k, v in pages.items()}; T = {k: text(v) for k, v in H_.items()}; ALL = " ".join(T.values())
# --- Vercel configuration
check(VJ.get("outputDirectory") == "dist" and VJ.get("buildCommand") == "python3 build.py" and VJ.get("cleanUrls") is True and VJ.get("trailingSlash") is True, "vercel.json: build command, output directory, clean URLs and trailing slash")
check(all(k in hdr for k in ["Content-Security-Policy", "X-Content-Type-Options", "X-Frame-Options", "Referrer-Policy", "Permissions-Policy", "Strict-Transport-Security"]), "vercel.json: security headers present")
check(not os.path.exists(D + "/_headers") and os.path.exists(D + "/404.html"), "dist has 404.html and no stray _headers file")
check(not re.search(r"playwright|PIL|subprocess", rd("build.py")), "build.py needs only the Python standard library (no browser on Vercel)")
# --- navigation
for k, h in H_.items():
    nav = re.search(r'<nav id="menu".*?</nav>', h, re.S).group(0)
    check(re.findall(r"<a [^>]*>(.*?)</a>", nav) == ["Home", "Roadmap", "Get Started"] and 'class="btn navcta"' in nav, f"nav is Home, Roadmap, Get Started (CTA last) on {k}")
check({d for d in os.listdir(D) if os.path.isdir(f"{D}/{d}")} == {"assets", "roadmap", "get-started", "privacy", "terms", "disclaimer"}, "only intended routes exist")
# --- required wording rules
src = " ".join(rd(f) for f in ["pages_content.py", "legal_content.py", "build.py"])
for w, pat in {"independent/dependent": r"independen|\bdependent", "founder": r"founder", "“for financial markets analysis” wording": r"markets? analysis|market-analysis|for financial markets", "slogan 'Six AI Agents. One'": r"Six AI Agents\. One|One Shared Goal\.|Different Roles\. Shared|Six agents\. one", "intelligence": r"intelligence", "“assets and markets” pairing": r"assets and markets", "paper trading": r"paper trading", "fake app access": r"waitlist|log in|sign up|register"}.items():
    check(not re.search(pat, ALL, re.I) and not re.search(pat, src.replace("independen|\\bdependent", ""), re.I) if w not in ("“for financial markets analysis” wording",) else not re.search(pat, ALL, re.I), f"absent everywhere: {w}")
check("autonomous collaborative ai swarm system" in T["home"].lower() and "analyze, discuss and forecast financial assets" in T["home"].lower(), "home defines Zecto AI as an autonomous collaborative AI swarm system that analyzes, discusses and forecasts financial assets and markets")
check(not re.search(r"sadiq|portrait|linkedin|sadiqx2p", ALL + " ".join(H_.values()), re.I), "no founder, portrait or personal links")
# --- complete sentences everywhere in main
main = {k: re.search(r"<main id=\"main\">(.*?)</main>", h, re.S).group(1) for k, h in H_.items()}
bad = []
for k, m in main.items():
    for tag, cls, body in re.findall(r"<(p|li|td)( class=\"[^\"]*\")?[^>]*>(.*?)</\1>", m, re.S):
        if cls and any(c in cls for c in ["k", "role"]): continue
        t = text(body)
        if not t or re.match(r"^(Phase \d\d)$", t): continue
        if tag == "td" and m.count("<td>") and re.search(rf"<tr><td>{re.escape(body)}</td>", m): continue
        if not (re.search(r"[.?!:]$", t) and re.match(r"^[A-Z0-9$“\"]", t)): bad.append((k, t[:70]))
check(not bad, f"every paragraph, list item and table cell is a complete sentence ({len(bad)} violations) {bad[:4]}")
# --- product content
h = T["home"]
for s in ["What is Zecto AI?", "The six agents of Zecto AI", "War Room: how the agents work on their own", "Trading Room: how you work with the agents", "How the agents reach a forecast", "Financial assets covered by Zecto AI", "Why Zecto AI exists", "Frequently asked questions", "A swarm is a group of AI agents"]:
    check(s in h, f"home contains “{s}”")
for a in ["Nova", "Atlas", "Vega", "Echo", "Orion", "Makto"]: check(len(re.findall(f"<h3>{a}</h3>", H_["home"])) == 1, f"agent card for {a}")
war = text(re.search(r'id="war-room".*?</section>', H_["home"], re.S).group(0))
check(war.count("Makto") == 1 and "does not take part in the War Room" in war, "Makto only mentioned in the War Room to say it does not take part")
check("Nobody schedules tasks" in war and "configures them" in war and "guests" in war and "not every external agent can join automatically" in war.lower(), "War Room: autonomous, no scheduling or configuring, guests need checks")
check(all(x in h for x in ["Phantom", "EVM", "$10,000", "not blockchain transactions", "not USDC deposited", "separate, future capabilities", "Ethereum, BNB Chain, Base and Solana", "daily historical"]), "wallet, virtual USDC, simulated trades, chains and stock data stated accurately")
check("not a guarantee" in h, "forecasts qualified")
# --- roadmap
r = H_["roadmap"]
check([x for x in re.findall(r'<p class="k">Phase \d\d</p>.*?<h3>(.*?)</h3>', r, re.S)] == ["Development", "Marketing", "Monetisation", "Public Launching", "Onchain Deployment"], "roadmap: five phases in order")
check(r.count("Current phase") == 1 and r.count("Planned") == 4, "roadmap: one current phase, four planned")
check(not re.search(r"\d+\s?%|\b20\d\d\b|Q[1-4]\b|database|websocket|worker|queue|migration|postgres", T["roadmap"], re.I), "roadmap: no dates, percentages or engineering detail")
# --- get started & links
g = H_["get-started"]; check("Application Coming Soon" in T["get-started"] and "<form" not in g.lower() and "<input" not in g.lower(), "Get Started: coming soon, no forms")
for u in ["https://github.com/sediq247/zecto-ai", "https://x.com/zecto_ai", "https://t.me/zecto_ai", "https://discord.gg/WgaakGdQC", "https://youtu.be/IlGLHI5tzNg"]: check(u in g, f"Get Started links {u}")
check(set(re.findall(r"https://github\.com/[^\"' <]+", " ".join(H_.values()))) == {"https://github.com/sediq247/zecto-ai"}, "only verified GitHub repository linked")
# --- legal
for k, kws in {"privacy": ["wallet", "War Room", "Trading Room", "virtual", "A2A", "Gemini", "OpenRouter", "Cerebras", "Nigeria Data Protection Act 2023", "seed phrase", "retention", "Cookies"], "terms": ["Virtual USDC", "Simulated Trading", "External Guest Agent", "Makto", "Acceptable Use", "Limitation of Liability", "Governing Law", "No Real-Money Execution"], "disclaimer": ["Cryptocurrency Risk", "Stock Market Risk", "Virtual Portfolio", "Wallet and Blockchain Risk", "No Guarantee of Profit", "Regulatory"]}.items():
    check(all(w.lower() in T[k].lower() for w in kws), f"{k}: covers required topics")
check(not re.search(r"\[[A-Z][A-Z ,\-/]{6,}\]|TODO|TBD|PLACEHOLDER|lorem", ALL, re.I), "no unresolved placeholders")
# --- files, metadata, logo, fonts
used = set()
for f in glob.glob(D + "/**/*.html", recursive=True): used |= set(re.findall(r'(?:src|href)="/(assets/[^"]+)"', rd(f)))
used |= set(re.findall(r"url\(/(assets/[^)]+)\)", rd(D + "/assets/style.css"))); used |= {"assets/social-preview.png"}
present = {os.path.relpath(f, D) for f in glob.glob(D + "/assets/**/*", recursive=True) if os.path.isfile(f)}
check(present <= used, f"no unused files in dist/assets (extra: {present - used})"); check(all(os.path.exists(f"{D}/{u}") for u in used), "all referenced assets exist")
check(all("/assets/logo-120.webp" in h for h in H_.values()), "official logo used in header and footer on every page")
check(all(x in rd(D + "/assets/style.css") for x in ["inter-400.woff", "inter-display-600.woff", "font-display:swap"]), "Inter is self-hosted")
check(not [f for f in glob.glob(D + "/**/*", recursive=True) if os.path.isfile(f) and re.search(r"\.(py|md|env|map|zip|json|jpg)$", f)], "no source, config or personal photo files in dist")
pat = re.compile(r"(api[_-]?key\s*[:=]|secret[_-]?key|password\s*[:=]|BEGIN (RSA|PRIVATE)|AIza[0-9A-Za-z_\-]{10,}|sk-[A-Za-z0-9]{16,}|0x[a-fA-F0-9]{40})", re.I)
check(not [f for f in glob.glob(D + "/**/*", recursive=True) if os.path.isfile(f) and f.endswith((".html", ".css", ".js", ".txt")) and pat.search(rd(f))], "no secrets or wallet addresses")
for f in glob.glob(D + "/assets/*.png"): check(not Image.open(f).getexif(), f"no EXIF in {os.path.basename(f)}")
for k, h in H_.items():
    check(len(re.findall(r"<h1[ >]", h)) == 1 and bool(re.search(r'<meta name="description" content="[^"]{60,}', h)) and "og:title" in h and "twitter:card" in h, f"{k}: one h1, description, Open Graph, Twitter")
check(len({re.search(r"<title>(.*?)</title>", h).group(1) for h in H_.values()}) == 6, "unique titles")
# --- browser
internal = set()
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    for w in (360, 390, 768, 1024, 1280, 1920):
        pg = b.new_page(viewport={"width": w, "height": 900}); pg.on("console", lambda m: errs.append(m.text) if m.type in ("error", "warning") else None); pg.on("requestfailed", lambda r: errs.append("FAILED " + r.url))
        for s in ["", "roadmap/", "get-started/", "privacy/", "terms/", "disclaimer/"]:
            pg.goto(f"{U}/{s}"); pg.wait_for_timeout(100)
            if pg.evaluate("document.documentElement.scrollWidth>innerWidth"): fails.append(f"overflow {w}px /{s}")
            internal |= set(pg.eval_on_selector_all("a[href^='/']", "e=>e.map(x=>x.getAttribute('href'))"))
            if w == 1280:
                if not pg.evaluate("document.fonts.check('600 20px Inter')"): fails.append("Inter did not load")
                for a in pg.locator("a[href^=http]").all():
                    if "noopener" not in (a.get_attribute("rel") or ""): fails.append(f"external link without noopener /{s}")
        pg.close()
    check(not errs, f"no console errors, CSP violations or failed requests at 6 widths {errs[:3]}")
    check(all(b.new_page().goto(U + i.split("#")[0]).status == 200 for i in sorted(internal)), f"all {len(internal)} internal links return 200")
    check(b.new_page().goto(U + "/platform/").status == 404, "obsolete routes return 404")
    pg = b.new_page(viewport={"width": 390, "height": 800}); pg.goto(U); pg.click(".burger")
    check(pg.locator("#menu").is_visible() and pg.get_attribute(".burger", "aria-expanded") == "true", "mobile menu opens"); pg.keyboard.press("Escape"); check(not pg.locator("#menu").is_visible(), "mobile menu closes with Esc")
    pg = b.new_page(viewport={"width": 1280, "height": 800}, reduced_motion="reduce"); pg.goto(U); check(all(o == "1" for o in pg.evaluate("[...document.querySelectorAll('.reveal')].map(c=>getComputedStyle(c).opacity)")), "reduced motion: content visible")
    pg = b.new_page(viewport={"width": 1280, "height": 800}); pg.goto(U); foc = []
    for _ in range(6): pg.keyboard.press("Tab"); foc.append(pg.evaluate("document.activeElement.textContent.trim().slice(0,14)"))
    check(foc[0].startswith("Skip to") and foc[2:5] == ["Zecto AI", "Home", "Roadmap"] or foc[1:5] == ["Zecto AI", "Home", "Roadmap", "Get Started"], f"keyboard order {foc}")
    check(pg.evaluate("[...document.querySelectorAll('img')].every(i=>i.hasAttribute('alt'))") and pg.evaluate("[...document.querySelectorAll('svg[role=img]')].every(s=>s.getAttribute('aria-label'))"), "images and diagrams have alt text or labels")
    check(pg.evaluate("[...document.querySelectorAll('a,button')].every(e=>(e.textContent.trim()||e.getAttribute('aria-label')))"), "all links and buttons have accessible names")
    b.close()
print(f"PASSED {len(passes)}   FAILED {len(fails)}")
for f in fails: print("  FAIL:", f)
sys.exit(1 if fails else 0)
