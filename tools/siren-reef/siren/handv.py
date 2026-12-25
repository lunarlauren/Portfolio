# her hands up close: treading water (both, from front, above, side), singing, swimming
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':500,'height':500})
    from PIL import Image
    o=Image.new('RGB',(3000,1500))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    def cam(h,a,e,d=1.1): pg.evaluate("([h,a,e,d])=>{const v=game.mer.position.clone();game.arms[h].hand.getWorldPosition(v);const b=game.mer.rotation.y+a;game.look3(v.x+Math.sin(b)*d*Math.cos(e),v.y+Math.sin(e)*d,v.z+Math.cos(b)*d*Math.cos(e),v.x,v.y,v.z)}",[h,a,e,d])
    def put(n): pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%6*500,n//6*500))
    for n,(h,a,e) in enumerate([(0,.2,.6),(1,-.2,.6),(0,0,1.45),(1,1.57,.35),(0,-1.57,.35),(1,.5,.8)]):
        pg.evaluate("()=>{"+N%14+"}");cam(h,a,e);put(n)
    pg.evaluate("()=>{game.K.Space=1;"+N%50+"}")
    for n,(h,a,e) in enumerate([(0,.2,.3),(1,.2,.3),(1,1.2,.2)]): cam(h,a,e);put(6+n)
    pg.evaluate("()=>{game.K.Space=0;game.K.KeyW=1;"+N%50+"}")
    for n in range(9): pg.evaluate("()=>{"+N%6+"}");cam(n%2,[.5,-.5,2.6][n%3],.8,1.3);put(9+n)
    o.save('m.png')
'''
exec(src)
