import asyncio, sys, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT,"shots"),exist_ok=True)
from playwright.async_api import async_playwright

# Walks every beat of the demo deck and screenshots each beat and mid-transition.
# Usage: python3 tools/shoot.py [label ...]   (needs playwright + Chrome)
# sequence: (label, action, wait_seconds)
SEQ = [("s1b0", None, 2.5), ("s1b1", "R", 2.0), ("s1b2", "R", 2.5),
       ("tear_mid", "R", 1.1), ("s2b0", None, 3.0), ("s2b1", "R", 3.0), ("s2b2", "R", 3.5),
       ("ink_mid", "R", 0.9), ("s3b0", None, 3.5), ("s3b1", "R", 3.5), ("s3b2", "R", 4.5),
       ("flaps_mid", "R", 1.2), ("s4b0", None, 3.5), ("s4b1", "R", 4.0), ("s4b2", "R", 4.5),
       ("zoom_mid", "R", 0.7), ("s5b0", None, 5.0), ("s5b1", "R", 2.5), ("s5b2", "R", 3.5),
       ("fade_mid", "R", 0.5), ("s6b0", None, 2.0), ("s6b1", "R", 3.0), ("s6b2", "R", 3.5)]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome",
            args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={"width": 960, "height": 540}, device_scale_factor=1)
        logs = []
        pg.on("console", lambda m: logs.append(f"{m.type}: {m.text[:400]}"))
        pg.on("pageerror", lambda e: logs.append(f"pageerror: {e}"))
        await pg.goto("file://" + os.path.join(ROOT,"index.html"))
        only = sys.argv[1:]
        for label, act, w in SEQ:
            if act == "R":
                await pg.keyboard.press("ArrowRight")
            await pg.wait_for_timeout(int(w * 1000))
            if not only or label in only:
                await pg.screenshot(path=os.path.join(ROOT,"shots",f"{label}.png"))
        print("\n".join(logs[:40]))
        await b.close()

asyncio.run(main())
