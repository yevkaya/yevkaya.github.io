"""Render the browser icons from the logo: assets/images/favicon.svg, favicon-32.png and apple-touch-icon.png.

Source is the one-colour ivory mark in the solid cut, assets/images/logo/yevkaya-logo-tekrenk-kucuk-acik.svg (the
cut for small sizes; KULLANIM.md). The artwork is not changed. Ivory is made for dark ground and a browser tab can
be white, so the icons give the mark its ground:

  * favicon.svg / favicon-32.png: the mark's own paths on a disc of the logo's night colour (#041220) that fills
    its ring exactly, so the icon stays a round mark on light and dark tab bars;
  * apple-touch-icon.png: the mark on a full square of the same night colour (iOS rounds the corners itself and
    would otherwise fill transparency with black).

    python3 tools/icons.py

Requires: pip install playwright pillow && playwright install chromium (or an installed Chrome at CHROME)."""
import asyncio, io, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(next(p for p in (os.path.join(HERE, ".."), os.path.join(HERE, "..", "Portfolio")) if os.path.exists(os.path.join(p, "index.html"))))
IMG = os.path.join(SITE, "assets", "images")
SRC = os.path.join(IMG, "logo", "yevkaya-logo-tekrenk-kucuk-acik.svg")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
NIGHT = "#041220"


def favicon_svg():
    svg = open(SRC, encoding="utf-8").read()
    assert 'viewBox="0 0 200 200"' in svg, "unexpected viewBox in " + SRC
    body = re.sub(r"^.*?<svg[^>]*>", "", svg, flags=re.S).replace("</svg>", "")
    body = re.sub(r"<title>.*?</title>|<desc>.*?</desc>", "", body, flags=re.S).strip()
    r = float(re.search(r'd="M([0-9.]+),100a([0-9.]+)', svg).group(2))      # outer radius of the ring
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%.2f %.2f %.2f %.2f" width="64" height="64">'
            '<circle cx="100" cy="100" r="%.2f" fill="%s"/>%s</svg>\n') % (100 - r, 100 - r, 2 * r, 2 * r, r, NIGHT, body)


async def shot(page, html, size, transparent):
    tmp = os.path.join(SITE, "_icons_tmp.html")
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(html)
    try:
        await page.set_viewport_size({"width": size, "height": size})
        await page.goto("file://" + tmp, wait_until="load")
        await page.wait_for_timeout(200)
        return await page.screenshot(clip={"x": 0, "y": 0, "width": size, "height": size}, omit_background=transparent)
    finally:
        os.remove(tmp)


async def main():
    from playwright.async_api import async_playwright
    from PIL import Image
    with open(os.path.join(IMG, "favicon.svg"), "w", encoding="utf-8") as fh:
        fh.write(favicon_svg())
    async with async_playwright() as p:
        kw = {"args": ["--no-sandbox"]}
        if os.path.exists(CHROME):
            kw["executable_path"] = CHROME
        b = await p.chromium.launch(**kw)
        page = await b.new_page(device_scale_factor=1)
        base = "<!doctype html><meta charset='utf-8'><style>html,body{margin:0;background:%s}img{display:block}</style>"
        big = await shot(page, base % "transparent" + "<img src='assets/images/favicon.svg' width='256' height='256'>", 256, True)
        Image.open(io.BytesIO(big)).convert("RGBA").resize((32, 32), Image.LANCZOS).save(os.path.join(IMG, "favicon-32.png"), optimize=True)
        touch = await shot(page, base % NIGHT + "<img src='assets/images/logo/yevkaya-logo-tekrenk-kucuk-acik.svg' width='128' height='128' style='margin:26px'>", 180, False)
        Image.open(io.BytesIO(touch)).convert("RGB").save(os.path.join(IMG, "apple-touch-icon.png"), optimize=True)
        await b.close()
    for f in ("favicon.svg", "favicon-32.png", "apple-touch-icon.png"):
        print(f, os.path.getsize(os.path.join(IMG, f)), "bytes")


if __name__ == "__main__":
    asyncio.run(main())
