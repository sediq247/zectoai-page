import threading,http.server,functools,io,sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
def serve(d,port):
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(*a):pass
    s=http.server.ThreadingHTTPServer(("127.0.0.1",port),functools.partial(Q,directory=d));threading.Thread(target=s.serve_forever,daemon=True).start()
serve("/home/claude/zm/dist",8791);serve("/home/claude/site/dist",8792)
pages=["","roadmap/","get-started/","privacy/","terms/","disclaimer/"]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (1280,1440,1920):
        res=[]
        for s in pages:
            ims=[]
            for port in (8791,8792):
                pg=b.new_page(viewport={"width":w,"height":900},reduced_motion="reduce");pg.goto(f"http://127.0.0.1:{port}/{s}");pg.wait_for_timeout(250)
                ims.append(Image.open(io.BytesIO(pg.screenshot(full_page=True))).convert("RGB"));pg.close()
            same=ims[0].size==ims[1].size and ImageChops.difference(*ims).getbbox() is None
            res.append("identical" if same else f"DIFF size {ims[0].size} vs {ims[1].size}")
        print(f"{w}px:",res)
