# usage: python3 cta.py <primary_hex> <accent_hex> <light_hex> <out.png>
import asyncio, sys
from playwright.async_api import async_playwright
P,A,L,OUT=sys.argv[1:5]
import os; F=os.path.expanduser('~/.cache/reelsmith/fonts')
HTML=f'''<link rel="stylesheet" href="file://{F}/poppins/800.css"><link rel="stylesheet" href="file://{F}/poppins/600.css">
<style>html,body{{margin:0;background:transparent}}</style>
<div style="width:1080px;height:330px;display:flex;justify-content:center;align-items:center"><div style="background:{P};border-radius:44px;padding:26px 60px;box-shadow:0 14px 0 {A};text-align:center">
<div style="font-family:Poppins;font-weight:600;font-size:44px;color:{L};letter-spacing:4px">Dr NIYO · Call / WhatsApp</div>
<div style="font-family:Poppins;font-weight:800;font-size:112px;color:#fff;line-height:1.1">📞 81293 68559</div></div></div>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':330})
        await pg.set_content(HTML); await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT,omit_background=True); await b.close()
asyncio.run(main())
