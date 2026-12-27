# The game's screens over http, so its own fonts load: ui.py out.png page w h [stage...]
import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
out,page,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);st=sys.argv[5:] or ['menu','play','ban','shop','end']
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox'])
    pg=b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:print('ERR',e))
    pg.on('response',lambda r:r.status>=400 and print('HTTP',r.status,r.url))
    pg.add_init_script("window.__stop=1;try{localStorage.clear()}catch(e){}")
    pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    pg.goto('http://127.0.0.1:8125/'+page); pg.set_default_timeout(120000); pg.wait_for_timeout(700)
    ims=[]
    def shot(n):
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(450); pg.screenshot(path='/tmp/u.png'); ims.append(Image.open('/tmp/u.png').convert('RGB'))
        r=pg.evaluate('''()=>{const o=[];for(const e of document.querySelectorAll('button,a,h1,h2,p,span,.win')){const r=e.getBoundingClientRect();if(!r.width||getComputedStyle(e).visibility=='hidden')continue;if(e.closest('#ban,.tag,#tags'))continue;if(r.left<-1||r.right>innerWidth+1||r.top<-1||r.bottom>innerHeight+1||e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!='inline')o.push((e.id||e.className||e.tagName)+' '+[r.left,r.top,r.right,r.bottom].map(Math.round)+' sw'+e.scrollWidth+'/'+e.clientWidth)}return o}''')
        if r: print(n,'OUT',r)
    if 'menu' in st:
        pg.evaluate("()=>{const o=document.querySelector('#start .over');if(window.__lv){o.hidden=false;document.getElementById('go').textContent='Continue level 10'};for(let i=0;i<8;i++){game.step(.05)};game.draw(.05)}") ; shot('menu')
    if 'menu2' in st:
        pg.evaluate("()=>{document.querySelector('#start .over').hidden=false;document.getElementById('go').textContent='Continue level 10';for(let i=0;i<8;i++)game.step(.05);game.draw(.05)}"); shot('menu2')
    if 'play' in st or 'ban' in st or 'shop' in st or 'end' in st:
        pg.click('#go'); pg.evaluate("()=>{game.draw(.05)}")
        if 'ban' in st: shot('ban')
        pg.evaluate("()=>{game.S.salvage=7;game.S.reefs=2;for(let i=0;i<80;i++)game.step(.05);game.K.Space=1;for(let i=0;i<12;i++)game.step(.05);game.draw(.05)}")
        if 'play' in st: shot('play')
    if 'shop' in st:
        pg.evaluate("()=>{document.getElementById('build').hidden=false;document.getElementById('build').click();document.getElementById('build').click();document.getElementById('hud').hidden=true;}"); shot('shop')
        pg.evaluate("()=>{const b=document.getElementById('back');b.click()}")
    if 'end' in st:
        pg.evaluate("()=>{document.getElementById('shop').hidden=true;document.getElementById('hud').hidden=true;document.getElementById('eh').textContent='The gunners got you';document.getElementById('ep').textContent='You reached level 4 and wrecked 9 ships.';document.getElementById('end').hidden=false}"); shot('end')
    W=sum(i.width for i in ims)+10*(len(ims)-1);o=Image.new('RGB',(W,h),'white');x=0
    for i in ims:o.paste(i,(x,0));x+=i.width+10
    o.save(out)
    b.close()
