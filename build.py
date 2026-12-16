"""Zecto marketing website generator. Run: python3 build.py  (optional env: SITE_URL; on Vercel VERCEL_PROJECT_PRODUCTION_URL is used automatically)
Layout, helpers and metadata live here; ALL page copy lives in pages_content.py."""
import os, shutil
SITE = os.environ.get("SITE_URL", "").strip().rstrip("/")
if not SITE and os.environ.get("VERCEL_PROJECT_PRODUCTION_URL"):  # set automatically by Vercel at build time
    SITE = "https://" + os.environ["VERCEL_PROJECT_PRODUCTION_URL"].strip().rstrip("/")
OUT = "dist"
L = dict(gh="https://github.com/sediq247/zecto-ai", x="https://x.com/zecto_ai", tg="https://t.me/zecto_ai",
         dc="https://discord.gg/WgaakGdQC", yt="https://youtu.be/IlGLHI5tzNg")
from icons_data import ICONS
NAMES = dict(gh="GitHub", x="X", tg="Telegram", dc="Discord", yt="YouTube")
def icon(k): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{ICONS[k]}"/></svg>'
def soc(k, label=None, cls="btn ghost soc"): return f'<a class="{cls}" href="{L[k]}" target="_blank" rel="noopener noreferrer" aria-label="{label or NAMES[k]} (opens in a new tab)">{icon(k)}{label or NAMES[k]}</a>'
def exti(k, t): return f'<a class="ico" href="{L[k]}" target="_blank" rel="noopener noreferrer">{icon(k)}{t}</a>'
NAV = [("", "Home"), ("roadmap", "Roadmap")]
LEGAL = [("privacy", "Privacy Policy"), ("terms", "Terms of Use"), ("disclaimer", "Financial Disclaimer")]
def href(s): return "/" if s == "" else f"/{s}/"
def page(slug, title, desc, body, n=0):
    path = href(slug)
    canon = f'<link rel="canonical" href="{SITE}{path}"><meta property="og:url" content="{SITE}{path}">' if SITE else ""
    og = f'<meta property="og:image" content="{SITE}/assets/social-preview.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Zecto AI logo"><meta name="twitter:image" content="{SITE}/assets/social-preview.png">' if SITE else ""
    cur = lambda s: ' aria-current="page"' if s == slug else ""
    nav = "".join(f'<a href="{href(s)}"{cur(s)}>{t}</a>' for s, t in NAV) + f'<a class="btn navcta" href="/get-started/"{cur("get-started")}>Get Started</a>'
    fl = lambda items: "".join(f'<a href="{href(s)}">{t}</a>' for s, t in items)
    ch = "".join(f'<a class="ico" href="{L[k]}" target="_blank" rel="noopener noreferrer" aria-label="Zecto on {NAMES[k]} (opens in a new tab)">{icon(k)}{NAMES[k]}</a>' for k in ["gh", "x", "tg", "dc", "yt"])
    robots = '<meta name="robots" content="noindex">' if slug == "404" else ""
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{robots}{canon}
<meta property="og:type" content="website"><meta property="og:site_name" content="Zecto AI"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">{og}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@zecto_ai"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}">
<meta name="theme-color" content="#080A12"><link rel="icon" href="/assets/favicon.ico" sizes="any"><link rel="icon" href="/assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="preload" href="/assets/fonts/inter-400.woff" as="font" type="font/woff" crossorigin><link rel="preload" href="/assets/fonts/inter-display-600.woff" as="font" type="font/woff" crossorigin><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="stylesheet" href="/assets/style.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap bar"><a class="brand" href="/" aria-label="Zecto AI home"><img class="logo" src="/assets/logo-120.webp" width="56" height="40" alt=""><span>Zecto AI</span></a>
<button class="burger" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><i></i><i></i><i></i></button>
<nav id="menu" aria-label="Main">{nav}</nav></div></header>
<main id="main">{body}</main>
<footer><div class="wrap fgrid"><div><a class="brand" href="/"><img class="logo" src="/assets/logo-120.webp" width="56" height="40" alt=""><span>Zecto AI</span></a><p class="muted small">An autonomous collaborative AI swarm system of six specialized AI agents.</p></div>
<div><h2>Site</h2>{fl([("", "Home"), ("roadmap", "Roadmap"), ("get-started", "Get Started")])}</div>
<div><h2>Legal</h2>{fl(LEGAL)}</div>
<div><h2>Official channels</h2>{ch}</div></div>
<div class="wrap small muted">Zecto AI provides AI-generated analysis and simulated trading for information and exploration. It is not investment advice, and its forecasts may be wrong. © Zecto AI.</div></footer>
<script src="/assets/site.js"></script></body></html>'''
def sec(h, inner, alt=False, id="", eyebrow=""):
    e = '<p class="eyebrow">' + eyebrow + "</p>" if eyebrow else ""
    hh = "<h2>" + h + "</h2>" if h else ""
    cls = "s alt" if alt else "s"
    ida = ' id="' + id + '"' if id else ""
    return '<section class="' + cls + '"' + ida + '><div class="wrap">' + e + hh + inner + "</div></section>"
def hero(h, p, extra="", eyebrow=""):
    e = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    return f'<section class="hero sub"><div class="wrap">{e}<h1>{h}</h1><p class="lead">{p}</p>{extra}</div></section>'
def cards(items): return '<div class="grid">' + "".join(f'<article class="card"><h3>{a}</h3><p>{b}</p></article>' for a, b in items) + '</div>'
exec(open("pages_content.py", encoding="utf8").read())
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + "/assets")
for slug, (t, d, b) in P.items():
    d_ = OUT + ("/" + slug if slug else ""); os.makedirs(d_, exist_ok=True)
    open(d_ + "/index.html", "w", encoding="utf8").write(page(slug, t, d, b, list(P).index(slug)))
open(OUT + "/404.html", "w", encoding="utf8").write(page("404", "Page not found | Zecto AI", "This page does not exist.", hero("Page not found", "That page does not exist.", '<div class="row"><a class="btn" href="/">Back to home</a></div>'), 99))
css = open("fonts.css").read() + open("style_base.css").read() + "\n" + open("style_extra.css").read()
open(OUT + "/assets/style.css", "w").write(css)
shutil.copy("site.js", OUT + "/assets/site.js")
os.makedirs(OUT + "/assets/fonts")
for f in os.listdir("assets_src/fonts"): shutil.copy("assets_src/fonts/" + f, OUT + "/assets/fonts/")
for f in ["logo-480.webp", "logo-120.webp", "favicon.ico", "favicon-32.png", "apple-touch-icon.png"]: shutil.copy("assets_src/" + f, OUT + "/assets/")
shutil.copy("assets_src/social-preview.png", OUT + "/assets/social-preview.png")
open(OUT + "/robots.txt", "w").write("User-agent: *\nAllow: /\n" + (f"Sitemap: {SITE}/sitemap.xml\n" if SITE else ""))
if SITE:
    open(OUT + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{href(s)}</loc></url>" for s in P) + "</urlset>")
print("built", len(P) + 1, "pages")
