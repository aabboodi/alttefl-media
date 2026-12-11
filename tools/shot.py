import sys,asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto("file:///home/claude/kids/"+sys.argv[1]); await pg.wait_for_timeout(1500)
        ids=await pg.eval_on_selector_all("section","e=>e.map(x=>x.id)")
        for i in ids:
            await (await pg.query_selector("#"+i)).screenshot(path=f"{sys.argv[2]}/{i}.png")
        await b.close()
asyncio.run(main())
