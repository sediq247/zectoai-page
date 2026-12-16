"""Builds a single-file hash-routed preview of dist/ (for sharing/preview only; deploy dist/ itself)."""
import re, json, base64
D = "dist"; slugs = ["", "roadmap", "get-started", "privacy", "terms", "disclaimer"]
rd = lambda p: open(p, encoding="utf8").read()
rw = lambda h: re.sub(r'href="/([a-z-]*)/?"', lambda m: 'href="#' + (m.group(1) or "home") + '"', h)
home = rd(D + "/index.html")
head = re.search(r'<header class="nav">.*?</header>', home, re.S).group(0); foot = re.search(r'<footer>.*?</footer>', home, re.S).group(0)
secs = ""; titles = {}
for s in slugs:
    h = rd(D + ("/" + s if s else "") + "/index.html"); m = re.search(r'<main id="main">(.*?)</main>', h, re.S).group(1)
    titles[s or "home"] = re.search(r"<title>(.*?)</title>", h).group(1); secs += f'<div class="route" data-route="{s or "home"}" hidden>{rw(m)}</div>'
def img(h): return re.sub(r'(src|href)="/assets/([a-z0-9-]+\.webp)"', lambda m: m.group(1) + '="data:image/webp;base64,' + base64.b64encode(open(D + "/assets/" + m.group(2), "rb").read()).decode() + '"', h)
secs = img(secs); head = img(head); foot = img(foot)
css = re.sub(r"url\(/assets/fonts/([a-z0-9-]+\.woff)\)", lambda m: "url(data:font/woff;base64," + base64.b64encode(open(D + "/assets/fonts/" + m.group(1), "rb").read()).decode() + ")", rd(D + "/assets/style.css")) + ":root{box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:calc(env(safe-area-inset-top,0px) + 72px);color-scheme:dark}.nav{top:env(safe-area-inset-top,0px)}body::before{content:'';position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);background:rgba(8,10,18,.95);z-index:60}.route[hidden]{display:none}"
router = '''(function(){var T=%s,R=document.querySelectorAll(".route");
function show(n){R.forEach(function(r){r.hidden=r.dataset.route!==n});document.title=T[n];document.querySelectorAll("#menu a").forEach(function(a){a.getAttribute("href")==="#"+(n)?a.setAttribute("aria-current","page"):a.removeAttribute("aria-current")});var m=document.getElementById("menu");if(m)m.classList.remove("open")}
function go(){var h=(location.hash||"#home").slice(1);if(T[h]){show(h);window.scrollTo(0,0);return}
var el=document.getElementById(h);if(el){var r=el.closest(".route");show(r?r.dataset.route:"home");el.scrollIntoView();return}show("home");window.scrollTo(0,0)}
addEventListener("hashchange",go);go()})();''' % json.dumps(titles)
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Zecto AI | Autonomous Collaborative AI Swarm System</title>
<meta name="claude:search" content="Marketing website for Zecto AI, a collaborative AI swarm system of six specialized agents (Nova, Atlas, Vega, Echo, Orion, Makto) that analyze, discuss and forecast crypto and stocks in a War Room and a Trading Room. Home, Roadmap with five phases, and a Get Started page where the application is coming soon. Dark theme with purple and cyan gradients.">
<meta name="description" content="Zecto AI is an autonomous collaborative AI swarm system where six specialized AI agents analyze, discuss and forecast crypto and stocks."><style>{css}</style></head><body><a class="skip" href="#main">Skip to content</a>{rw(head)}<main id="main">{secs}</main>{rw(foot)}<script>{rd(D+"/assets/site.js")}</script><script>{router}</script></body></html>'''
open("/mnt/user-data/outputs/zecto-preview.html", "w", encoding="utf8").write(page); print(len(page) // 1024, "KB")
