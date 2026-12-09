import asyncio, json, base64
from playwright.async_api import async_playwright
G=json.load(open('guiones.json'))
logo=open('/home/claude/serenvitta-contenido/marca/serenvitta-logo.svg').read()
lg='data:image/svg+xml;base64,'+base64.b64encode(logo.encode()).decode()
CSS="""*{margin:0}body{width:1080px;height:1920px;background:transparent;font-family:Inter;overflow:hidden}
.g{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(to bottom,rgba(0,0,0,0),rgba(0,0,0,.62))}
.t{position:absolute;left:70px;right:70px;top:1340px;text-align:center;color:#fff;font-size:66px;font-weight:600;line-height:1.18;text-shadow:0 3px 14px rgba(0,0,0,.55)}
.t b{color:#7CC6D3;font-weight:800}"""
END="""*{margin:0}body{width:1080px;height:1920px;background:transparent;font-family:Inter;overflow:hidden}
.g{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(14,77,92,0) 30%,rgba(14,77,92,.93) 62%)}
.c{position:absolute;left:80px;right:80px;top:1180px;text-align:center;color:#fff}
.c h1{font-size:72px;font-weight:800;line-height:1.1}
.btn{display:inline-block;margin-top:44px;background:#fff;color:#0E4D5C;font-size:46px;font-weight:700;padding:26px 54px;border-radius:70px}
.logo{margin-top:60px;height:110px;filter:brightness(0) invert(1)}
.d{margin-top:18px;font-size:28px;opacity:.85}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
    for r in G:
      for i,t in enumerate(r['subs']):
        await pg.set_content(f"<style>{CSS}</style><div class=g></div><div class=t>{t}</div>"); await pg.wait_for_timeout(150)
        await pg.screenshot(path=f"{r['id']}_s{i+1}.png",omit_background=True)
    await pg.set_content(f"<style>{END}</style><div class=g></div><div class=c><h1>Escríbenos por<br>mensaje privado</h1><div class=btn>y te lo enseñamos 💧</div><br><img class=logo src='{lg}'><div class=d>Distribuidora independiente Enagic®</div></div>"); await pg.wait_for_timeout(400)
    await pg.screenshot(path='end.png',omit_background=True)
    await b.close()
asyncio.run(main())
