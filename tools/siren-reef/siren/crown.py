# the crown and nape up close, where the long hair starts: both sides, three-quarter back, back, from above, then swimming
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':600,'height':600})
    from PIL import Image
    o=Image.new('RGB',(2400,1200))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    for n,(a,e) in enumerate([(1.571,0),(-1.571,.1),(2.3,.15),(3.14,.15),(2.6,.8),(.8,.5),(2.5,.7),(1.571,.2)]):
        if n==6: pg.evaluate("()=>{game.K.KeyW=1;"+N%60+"}")
        pg.evaluate("([a,e])=>{const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(0,1.42,-.05).applyMatrix4(h.matrixWorld),c=Math.cos(e)*1.25,q=V().set(Math.sin(a)*c,1.42+Math.sin(e)*1.25,-.05+Math.cos(a)*c).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%4*600,n//4*600))
    o.save('m.png');b.close()
'''
exec(src)
