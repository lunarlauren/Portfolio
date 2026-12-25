# hairline and front hair up close: front, three-quarter both ways, side, from above and below, then swimming seen from ahead, and singing
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':600,'height':600})
    from PIL import Image
    o=Image.new('RGB',(3000,1200))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    def cam(n,a,e,d=1.05): pg.evaluate("([a,e,d])=>{const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(0,1.53,.0).applyMatrix4(h.matrixWorld),c=Math.cos(e)*d,q=V().set(Math.sin(a)*c,1.53+Math.sin(e)*d,Math.cos(a)*c).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,d]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%5*600,n//5*600))
    for n,(a,e) in enumerate([(0,0),(.45,.05),(-.8,.05),(1.571,.05),(-1.2,.2),(0,.8),(.5,-.35)]): cam(n,a,e)
    pg.evaluate("()=>{game.K.Space=1;"+N%50+"}");cam(7,.3,.1,1.6)
    pg.evaluate("()=>{game.K.Space=0;game.K.KeyW=1;"+N%50+"}");cam(8,.4,.5,1.5);cam(9,-.7,.2,1.6)
    o.save('m.png')
'''
exec(src)
