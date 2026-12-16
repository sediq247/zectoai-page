"""Maintainer tool (needs Playwright): renders assets_src/social-preview.png from the official logo. Not run on Vercel."""
import base64
from playwright.sync_api import sync_playwright
logo = base64.b64encode(open("assets_src/logo-480.webp", "rb").read()).decode()
card = f'''<body style="margin:0;width:1200px;height:630px;background:radial-gradient(70% 90% at 80% 0,#8B5CF640,transparent),#080A12;color:#F8FAFC;font-family:Inter,Arial,sans-serif;display:flex;align-items:center;gap:60px;padding:0 90px;box-sizing:border-box">
<img src="data:image/webp;base64,{logo}" style="width:330px;height:auto"><div><div style="font-size:96px;font-weight:700;letter-spacing:-3px">Zecto AI</div>
<div style="font-size:32px;color:#cbd5e1;max-width:640px;line-height:1.35;margin-top:10px">An autonomous collaborative AI swarm system where six specialized AI agents analyze, discuss and forecast crypto and stocks.</div></div></body>'''
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630}); pg.set_content(card); pg.screenshot(path="assets_src/social-preview.png"); b.close()
