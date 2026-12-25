src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':402,'height':806},device_scale_factor=2.5")
src+='''
    pg.set_default_timeout(120000)
    pg.evaluate("()=>{for(let i=0;i<100;i++){game.step(.05);game.draw(.05)}}");pg.click('#go');pg.evaluate("()=>{for(let i=0;i<90;i++){game.step(.05);game.draw(.05)}}");pg.screenshot(path='e1.png');b.close()
'''
exec(src)
