import asyncio, glob, sys, os
from playwright.async_api import async_playwright
async def main():
    fs=sorted(glob.glob('/home/claude/car2/html/*.html'))
    if len(sys.argv)>1: fs=[f for f in fs if any(a in f for a in sys.argv[1:])]
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await br.new_page(viewport={"width":1080,"height":1350})
        for f in fs:
            await pg.goto('file://'+f); await pg.wait_for_timeout(250)
            out='/home/claude/car2/png/'+os.path.basename(f).replace('.html','.png')
            await pg.screenshot(path=out)
        await br.close()
asyncio.run(main())
