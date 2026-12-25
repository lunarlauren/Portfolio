src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("m.type=='error' and","m.type in('error','warning') and")
src+='''
    D="game.draw(.02);game.draw(.02)"
    pg.evaluate("game.step(.5);"+D); pg.screenshot(path='a.png')
    pg.click('#go')
    N="for(let i=0;i<%d;i++){game.step(.033);game.draw(.033)}"
    pg.evaluate("()=>{game.K.KeyW=1;"+N%26+"}");pg.screenshot(path='b.png')
    pg.evaluate("()=>{game.K.KeyD=1;"+N%16+"}");pg.screenshot(path='c.png')
    pg.evaluate("()=>{game.K.KeyW=game.K.KeyD=0;game.K.Space=1;"+N%45+"}");pg.screenshot(path='d.png')
    pg.evaluate("()=>{document.getElementById('hud').hidden=document.getElementById('tags').hidden=document.getElementById('mark').hidden=true;document.getElementById('ban').className='';Object.assign(game.me,{x:-2,z:-32});game.S.mode='start';"+N%4+"}")
    pg.screenshot(path='e.png',clip={'x':60,'y':200,'width':270,'height':388})
    print(pg.evaluate("""()=>{const a=performance.now();for(let i=0;i<60;i++)game.hair(1/60,i/60);return 'hair ms/frame '+((performance.now()-a)/60).toFixed(2)+' '+game.info()}"""))
    b.close()
'''
exec(src)
