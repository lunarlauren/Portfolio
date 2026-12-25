src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':1440,'height':900},device_scale_factor=2")
src+='''
    pg.set_default_timeout(200000)
    from PIL import Image
    f="""([kind,base])=>{const g=game,P=[];const t0=g.pr();let last='';for(let i=0;i<1600;i++){let ms=kind==='cap'?33.3:kind==='fast'?16.7:Math.max(16.7,base*(g.pr()/t0)**2*(g.shadow()?1:.85)*(g.pace.low?.7:1)+3);g.watchPace(ms);const s=g.pr().toFixed(2)+(g.shadow()?' shadows':'')+(g.pace.low?' low':'');if(s!==last){P.push(i+': '+s+' '+ms.toFixed(0)+'ms');last=s}}return P}"""
    for a in (['fast',0],['cap',0],['gpu',30],['gpu',70],['gpu',220]):
        pg.reload();pg.wait_for_timeout(600);print(a,pg.evaluate(f,a))
    # does time pass at true speed when frames are slow?
    pg.reload();pg.wait_for_timeout(600)
    print(pg.evaluate("()=>{game.S.mode='play';const a=game.S.t;return a}"))
    b.close()
'''
exec(src)
