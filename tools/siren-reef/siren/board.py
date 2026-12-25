from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':780}); pg.on('pageerror',lambda e:print('ERR',e))
    pg.add_init_script('window.__stop=1')
    pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    pg.goto('http://127.0.0.1:8125/playseafoam/boarding.html'); pg.wait_for_timeout(500)
    D="for(let i=0;i<30;i++){game.step(.033);game.draw(.033)}"
    pg.evaluate("()=>{"+D+"}"); pg.screenshot(path='/tmp/1.png'); pg.click('#go')
    pg.click('#sing')
    print(pg.evaluate("""()=>{const g=game;let i=0,phase='swim';for(;i<6000&&g.S.mode==='play';i++){const s=g.ships.find(s=>!s.sink);const dx=s.x-g.me.x,dz=s.z-g.me.z,d=Math.hypot(dx,dz);if(s.lured&&phase==='swim'){phase='dive';document.getElementById('dive').click()}const v=(phase==='dive'||d>22)?8*.033:0;g.me.x+=dx/d*Math.min(v,d);g.me.z+=dz/d*Math.min(v,d);g.me.a=Math.atan2(dx,dz);g.step(.033);if(i>40&&!window.shot){window.shot=1}}return [g.S.mode,Math.round(i*.033)+'s',phase,g.S.hp,document.getElementById('eh').textContent,document.getElementById('continueStory').hidden]}"""))
    pg.evaluate("()=>{game.draw(.03)}");pg.screenshot(path='/tmp/3.png')
    pg.click('#continueStory'); pg.wait_for_timeout(600); print(pg.url, '|', pg.inner_text('body')[:220].replace('\n',' / ')); pg.screenshot(path='/tmp/4.png')
    pg.goto('http://127.0.0.1:8125/playseafoam/boarding.html'); pg.wait_for_timeout(400); pg.click('#go'); pg.click('#sing'); pg.evaluate("()=>{game.K.KeyW=1;for(let i=0;i<80;i++){game.step(.033);game.draw(.033)}}"); pg.screenshot(path='/tmp/2.png')
    b.close()
o=Image.new('RGB',(1560,780))
for n in range(4): o.paste(Image.open(f'/tmp/{n+1}.png'),(n*390,0))
o.save('/tmp/b.png')
