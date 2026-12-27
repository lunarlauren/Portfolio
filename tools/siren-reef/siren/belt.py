# pearl belt up close all the way round, treading water with the sea lifted off, then singing, in the stroke and small as on the menu, two builds under each other: belt.py index.html old.html
import sys
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
from PIL import Image
A=sys.argv[1:] or ['index.html','old.html'];O=Image.new('RGB',(3600,900*len(A)))
for row,f in enumerate(A):
    src=base.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000);o=O
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';document.getElementById('start').hidden=true;game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    pg.set_viewport_size({'width':600,'height':450});pg.wait_for_timeout(500)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    def cam(n,a,e=.1,d=1.0):
        pg.evaluate("([a,e,d])=>{const h=game.mer.children.find(c=>c.children.some(x=>x.isBone)),V=()=>game.mer.position.clone(),v=V().set(0,.36,0).applyMatrix4(h.matrixWorld),c=Math.cos(e)*d,q=V().set(Math.sin(a)*c,.36+Math.sin(e)*d,Math.cos(a)*c).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,d]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%6*600,row*900+n//6*450))
    for n,a in enumerate([0,.6,-.6,1.571,-1.571,-2.4,2.6]): pg.evaluate("()=>{"+N%12+"}");cam(n,a)
    pg.evaluate("()=>{game.K.Space=1;"+N%50+"}");cam(7,.3);cam(8,.3,.15,2.6)
    pg.evaluate("()=>{game.K.Space=0;game.K.KeyW=1;"+N%70+"}")
    for n,(a,e) in enumerate([(.5,0),(-1.2,.1),(1.3,-.2)]): cam(9+n,a,e,1.2);pg.evaluate("()=>{"+N%9+"}")
    b.close()
'''
    exec(src)
O.save('m.png')
