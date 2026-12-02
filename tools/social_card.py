"""Render assets/images/social-card.jpg (1200×630, the Open Graph / link-preview image).

The card is laid out as HTML with the site's own fonts and rendered with headless Chromium
(Playwright). Run from the repository root or from tools/:

    python3 tools/social_card.py

Requires: pip install playwright pillow && playwright install chromium (or an installed Chrome at CHROME)."""
import asyncio, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = next(p for p in (os.path.join(HERE, ".."), os.path.join(HERE, "..", "Portfolio")) if os.path.exists(os.path.join(p, "index.html")))
OUT = os.path.join(SITE, "assets", "images", "social-card.jpg")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")

HEX = []
for row in range(-1, 9):
    for col in range(-1, 14):
        x = 95 * col + (47.5 if row % 2 else 0)
        y = 82 * row
        HEX.append(f'<path d="M{x} {y+55} l27.5-47.6 h55 l27.5 47.6 -27.5 47.6 h-55z"/>')

HTML = f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{os.path.abspath(os.path.join(SITE, 'styles.css'))}">
<style>
  html, body {{ margin: 0; }}
  /* the ivory lockup signs the card; the twisted-cord mark, cropped by the right edge, is a quiet watermark */
  .card {{ position: relative; width: 1200px; height: 630px; overflow: hidden; color: #f2f4f7;
    background: radial-gradient(circle at 84% 30%, rgba(80, 161, 211,0.16), transparent 42%),
                linear-gradient(135deg, #0b1620 0%, #101d29 58%, #0d1923 100%); }}
  .hex {{ position: absolute; inset: 0; fill: none; stroke: rgba(144, 196, 236,0.07); stroke-width: 1; }}
  .fade {{ position: absolute; inset: 0; background: linear-gradient(0deg, #0d1923 0%, rgba(13, 25, 35,0) 45%); }}
  .mark {{ position: absolute; right: -150px; top: -40px; width: 620px; height: 620px; opacity: 0.075; }}
  .lockup {{ position: absolute; left: 77px; top: 132px; width: auto; height: 150px; }}
  .bar {{ position: absolute; left: 84px; top: 330px; width: 64px; height: 2px; background: #e69f00; }}
  .sub {{ position: absolute; left: 84px; top: 362px; margin: 0; white-space: nowrap; color: #dde1e4; font-family: var(--text); font-size: 27px; font-weight: 300; letter-spacing: -0.005em; line-height: 1.32; }}
  .sub b {{ color: #f2f4f7; font-weight: 400; }}
  .foot {{ position: absolute; left: 84px; right: 84px; bottom: 60px; display: flex; justify-content: space-between; align-items: baseline;
           color: #929ba4; font-family: var(--mono); font-size: 19px; letter-spacing: 0.14em; text-transform: uppercase; }}
  .foot .url {{ color: #f2f4f7; }}
  .rule {{ position: absolute; left: 84px; right: 84px; bottom: 112px; height: 1px; background: rgba(236, 239, 244,0.17); }}
</style></head><body>
<div class="card">
  <svg class="hex" viewBox="0 0 1200 630" width="1200" height="630">{''.join(HEX)}</svg>
  <div class="fade"></div>
  <img class="mark" src="file://{os.path.abspath(os.path.join(SITE, 'assets', 'images', 'logo', 'yevkaya-logo-tekrenk-acik.svg'))}" alt="">
  <img class="lockup" src="file://{os.path.abspath(os.path.join(SITE, 'assets', 'images', 'logo', 'yevkaya-lockup-tekrenk-acik.svg'))}" alt="">
  <div class="bar"></div>
  <p class="sub"><b>Lattice gauge dynamics</b> · quantum many-body simulation · scientific computing</p>
  <div class="rule"></div>
  <div class="foot"><span class="url">yevkaya.com</span><span>M.Sc. Physics · LMU Munich</span></div>
</div>
</body></html>"""


async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        kw = {"args": ["--no-sandbox"]}
        if os.path.exists(CHROME):
            kw["executable_path"] = CHROME
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        # load from a file next to styles.css: set_content() runs on about:blank, where Chromium refuses the
        # file:// font URLs and silently falls back to Times; a real file origin loads the self-hosted fonts
        tmp = os.path.join(SITE, "_social_card_tmp.html")
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write(HTML.replace(f"file://{os.path.abspath(os.path.join(SITE, 'styles.css'))}", "styles.css")
                         .replace(f"file://{os.path.abspath(os.path.join(SITE, 'assets', 'images', 'logo'))}/", "assets/images/logo/"))
        try:
            await pg.goto("file://" + os.path.abspath(tmp), wait_until="load")
            await pg.evaluate("document.fonts.ready")
            fams = await pg.evaluate("[...document.fonts].filter(f => f.status === 'loaded').map(f => f.family)")
            assert any("Newsreader" in f for f in fams) and any("Plex Mono" in f for f in fams), f"site fonts did not load: {fams}"
            # both logo files must have loaded and the lockup must sit fully on the card
            box = await pg.evaluate("""(() => { const l = document.querySelector('.lockup'), m = document.querySelector('.mark');
                const r = l.getBoundingClientRect(); return {lockup: l.complete && l.naturalWidth > 0, mark: m.complete && m.naturalWidth > 0,
                right: Math.round(r.right), bottom: Math.round(r.bottom)}; })()""")
            print(box)
            assert box["lockup"] and box["mark"], f"logo image did not load: {box}"
            sub = await pg.evaluate("Math.round(document.querySelector('.sub').getBoundingClientRect().right)")
            assert sub <= 1116, f"subtitle runs past the right margin: {sub}"
            assert box["right"] < 1116 and box["bottom"] < 330, f"lockup does not fit: {box}"
        finally:
            os.remove(tmp)
        await pg.wait_for_timeout(300)
        png = await pg.screenshot(clip={"x": 0, "y": 0, "width": 1200, "height": 630})
        await b.close()
    # JPEG, not a 256-colour PNG: the logo is all soft glow, and a palette turns its copper quark orange and bands
    # the halos (measured: colour error up to dE 24). As a true-colour PNG the card weighs 0.8 MB, above what
    # messengers accept for a preview; at quality 90 without chroma subsampling it is about 0.11 MB and clean.
    import io
    from PIL import Image
    Image.open(io.BytesIO(png)).convert("RGB").save(OUT, "JPEG", quality=90, subsampling=0, optimize=True, progressive=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    asyncio.run(main())
