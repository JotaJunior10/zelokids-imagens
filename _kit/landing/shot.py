import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for nome,w in [('pc',1314),('mobile',390)]:
            pg = await b.new_page(viewport={'width':w,'height':900}, device_scale_factor=1)
            await pg.goto('file:///home/claude/lp/landing/protetor-de-quina-rolo-PREVIA-v1.html')
            await pg.wait_for_timeout(1500)
            await pg.evaluate("document.querySelectorAll('.zk-foto').forEach(f=>f.classList.add('zk-in'))")
            h = await pg.evaluate("document.body.scrollHeight")
            await pg.evaluate("window.scrollTo(0, 2500)"); await pg.wait_for_timeout(500)
            r = await pg.evaluate("(()=>{const a=document.querySelector('#zk-barra a');const s=getComputedStyle(document.getElementById('zk-barra'));const b=a.getBoundingClientRect();return [s.opacity,Math.round(b.height),Math.round(b.left),Math.round(window.innerWidth-b.right)]})()")
            print(nome, 'altura', h, 'barra', r)
            await pg.evaluate("window.scrollTo(0,0)")
            await pg.screenshot(path=f'preview-{nome}.png', full_page=True)
        await b.close()
asyncio.run(main())
