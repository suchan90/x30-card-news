from playwright.sync_api import sync_playwright
import os

OUTPUT_DIR = r"C:\Users\user\Desktop\cowork\claude class\get in\x30"
HTML_PATH = os.path.join(OUTPUT_DIR, "card-news-tax-account.html")
URL = "http://localhost:7788/card-news-tax-account.html"

CARD_WIDTH  = 1080
CARD_HEIGHT = 1350
DPR = 2  # capture at 2× then save — Playwright clips at CSS px, so DPR=1 is fine for exact px

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(
        viewport={"width": CARD_WIDTH, "height": CARD_HEIGHT},
        device_scale_factor=1,
    )
    page.goto(URL, wait_until="networkidle")
    page.wait_for_timeout(2000)  # let fonts load

    # Get total number of slides
    count = page.evaluate("document.querySelectorAll('.slide').length")
    print(f"Found {count} slides")

    for i in range(count):
        # Show only slide i, scroll to top
        page.evaluate(f"""
            var slides = document.querySelectorAll('.slide');
            var labels = document.querySelectorAll('.deck-label');
            slides.forEach(function(s, idx) {{
                s.style.display = idx === {i} ? 'block' : 'none';
            }});
            labels.forEach(function(l) {{ l.style.display = 'none'; }});
            document.body.style.padding = '0';
            document.body.style.gap = '0';
            document.body.style.background = 'transparent';
            window.scrollTo(0, 0);
        """)
        page.wait_for_timeout(500)

        out_path = os.path.join(OUTPUT_DIR, f"card-0{i+1}.png")
        page.screenshot(
            path=out_path,
            clip={"x": 0, "y": 0, "width": CARD_WIDTH, "height": CARD_HEIGHT},
        )
        print(f"Saved: card-0{i+1}.png")

    browser.close()
    print("Done.")
