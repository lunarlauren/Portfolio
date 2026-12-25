# the tail: hips up close from three sides, whole tail at rest from all sides, singing, swimming from the side, above and behind, then two phone screens as in play
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    from PIL import Image
    o=Image.new('RGB',(3000,1400))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';document.getElementById('start').hidden=true;game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    def put(n): pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%6*500,n//6*700))
    pg.set_viewport_size({'width':500,'height':700});pg.wait_for_timeout(400)
    pg.evaluate("()=>{game.K.KeyW=1;"+N%60+"}");put(11);pg.evaluate("()=>{game.K.KeyW=0;"+N%90+"}");put(10)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    def cam(a,d,y,ty,k=0): pg.evaluate("([a,d,y,ty,k])=>{const p=game.mer.position,b=game.mer.rotation.y,x=p.x-Math.sin(b)*k,z=p.z-Math.cos(b)*k;game.look3(x+Math.sin(b+a)*d,p.y+y,z+Math.cos(b+a)*d,x,p.y+ty,z)}",[a,d,y,ty,k])
    for n,(a,d,y,ty,k) in enumerate([(.3,1.9,.1,-.05,.1),(1.571,1.9,.1,-.05,.1),(2.5,2.2,.1,-.05,.1),(.5,5.2,-.8,-1.1,.9),(1.571,5.2,-.8,-1.1,1.3),(-2.5,5.2,-.8,-1.1,.9)]):
        pg.evaluate("()=>{"+N%12+"}");cam(a,d,y,ty,k);put(n)
    pg.evaluate("()=>{game.K.Space=1;"+N%50+"}");cam(.6,4.4,1.3,.2,.3);put(6)
    pg.evaluate("()=>{game.K.Space=0;game.K.KeyW=1;"+N%70+"}")
    for n,(a,d,y,ty,k) in enumerate([(1.571,4.2,1.0,0,2.2),(3.14,2.6,2.6,0,1.9),(2.4,3.2,2.2,0,2.4)]): cam(a,d,y,ty,k);put(7+n);pg.evaluate("()=>{"+N%9+"}")
    o.save('m.png');b.close()
'''
exec(src)
