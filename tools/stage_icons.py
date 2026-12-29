import asyncio,base64,io
from lib import *
from PIL import Image
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=ARGS);c=await b.new_context(service_workers='block');p=await c.new_page()
        src=open('/home/claude/bereishit-reading-game/build.js',encoding='utf8').read().replace('return{portrait:portrait,','return{__shoot:shoot,portrait:portrait,')
        async def h(r): await r.fulfill(body=src,content_type='text/javascript; charset=utf-8')
        await p.route('**/build.js*',h);await p.goto('http://localhost:8123/index.html');await p.wait_for_timeout(2500)
        await p.evaluate("()=>{localStorage.setItem('bereishit.intro','1');document.body.classList.remove('splash');gender='boy';gatesOpen=24;setGate(3);startStage('points',true);pickFriend('alef')}");await p.wait_for_timeout(6000)
        await p.evaluate("()=>new Promise(r=>BUILD.need(()=>MD.load('assets/market.dat').then(r)))")
        T=['etrog','k_sclothes','@temple','gavia','dvash','havdala','lev','zayit','chumash','talit','yayin','kipa','k_sgarden','lulav','mezuza','k_sbooks','nerot','sidur','arava','pesach','kupa','shma','shofar','tefilin']
        o=Image.new('RGB',(6*200,4*200),(255,243,196))
        for i,k in enumerate(T):
            u=await p.evaluate("""k=>{let g;if(k==='@temple')g=scene.children.find(c=>c.isGroup&&c.position.z===-19&&c.position.x===0);else if(k.startsWith('k_')){g=new THREE.Group();g.add(MD.mesh(k))}else g=houses.find(h=>h.kind===k).g;g.visible=true;g.position.set(0,0,0);g.rotation.set(0,0,0);g.scale.setScalar(1);g.traverse(o=>{if(o!==g&&o.parent===g&&o.position.y>2.5&&k!=='x')o.visible=false});(window.__c=window.__c||[]).push(k+':'+g.children.map(o=>o.type+o.position.y.toFixed(1)+(o.visible?'':'x')).join(','));const c=BUILD.__shoot(g,480);return c.toDataURL('image/png')}""",k)
            im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');bb=im.getbbox();im=im.crop(bb);s=max(im.size);q=Image.new('RGBA',(s,s));q.paste(im,((s-im.width)//2,s-im.height));q=q.resize((192,192),Image.LANCZOS);q.save(f'/home/claude/bereishit-reading-game/assets/st/{i}.webp',quality=86);o.paste(q,((i%6)*200+4,(i//6)*200+4),q)
        print(await p.evaluate('__c'));o.save('st.png');await b.close()
asyncio.run(main())
