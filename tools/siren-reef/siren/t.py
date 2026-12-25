from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':780})
    pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:m.type=='error' and print('C',m.text))
    pg.add_init_script('window.__stop=1')
    pg.route('**/*',lambda r: r.fulfill(path='x/package/build/three.min.js',content_type='text/javascript') if 'three' in r.request.url else (r.continue_() if r.request.url.startswith('file') else r.abort()))
    pg.goto('file:///home/claude/siren/index.html'); pg.wait_for_timeout(500)
    pg.evaluate('game.step(.5);game.draw(.02)'); pg.screenshot(path='a.png')
    pg.click('#go')
    # sing from spot, close-ups
    print(pg.evaluate('''()=>{const s=game.ships[0];Object.assign(game.me,{x:8,z:-40});game.K.Space=1;for(let i=0;i<90;i++)game.step(.033);game.draw(.02);return [s.charm,s.lured,game.S.hp]}''')); pg.screenshot(path='b.png')
    # bot: park behind nearest rock from ship, sing in pulses, through the whole game
    print(pg.evaluate('''()=>{const g=game,log=[];let w=0;for(let i=0;i<36000&&g.S.mode=='play';i++){const s=g.ships.find(s=>!s.sink);if(s){let best,bd=1e9;for(const r of g.rocks){const d=Math.hypot(r.x-s.x,r.z-s.z);if(d<bd&&d>9){bd=d;best=r}}
      const dx=best.x-s.x,dz=best.z-s.z,d=Math.hypot(dx,dz),k=best.r+4,tx=best.x+dx/d*k,tz=best.z+dz/d*k,ex=tx-g.me.x,ez=tz-g.me.z,q=Math.hypot(ex,ez);if(q>1){const v=Math.min(q,8*.033);g.me.x+=ex/q*v;g.me.z+=ez/q*v}g.K.Space=g.S.voice>.05&&!(i%400>300)?1:0}
      g.step(.033);if(g.S.wrecks>w){w=g.S.wrecks;log.push([w,Math.round(i*.033),g.S.hp])}}return JSON.stringify([log,g.S.mode,g.S.hp,g.S.wrecks])}'''))
    pg.evaluate('game.draw(.02)');pg.screenshot(path='c.png')
    b.close()
