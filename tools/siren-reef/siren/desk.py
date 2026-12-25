src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':1280,'height':800},device_scale_factor=2")
src+='''
    pg.set_default_timeout(120000)
    pg.evaluate("()=>{for(let i=0;i<120;i++){game.step(.05);game.draw(.05)}}");pg.screenshot(path='d1.png')
    pg.evaluate("()=>{game.S.mode='play';document.querySelector('#start').hidden=true;game.K.KeyW=1;Object.assign(game.me,{x:-6,z:-30});for(let i=0;i<70;i++){game.step(.0333);game.draw(.0333)}}");pg.screenshot(path='d2.png');print(pg.evaluate("game.pr()"))
    b.close()
'''
exec(src)
