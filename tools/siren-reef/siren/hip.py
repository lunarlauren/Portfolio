# where bodice, hips and tail meet, up close: from four sides treading water, singing, in the stroke, two builds under each other: hip.py index.html old.html
import sys
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
from PIL import Image
A=sys.argv[1:] or ['index.html','old.html'];O=Image.new('RGB',(3600,520*len(A)))
for row,f in enumerate(A):
    src=base.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000);o=O
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';document.getElementById('start').hidden=true;game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    pg.set_viewport_size({'width':400,'height':520});pg.wait_for_timeout(500)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    def cam(a,d,y,ty,k=0): pg.evaluate("([a,d,y,ty,k])=>{const p=game.mer.position,b=game.mer.rotation.y,x=p.x-Math.sin(b)*k,z=p.z-Math.cos(b)*k;game.look3(x+Math.sin(b+a)*d,p.y+y,z+Math.cos(b+a)*d,x,p.y+ty,z)}",[a,d,y,ty,k])
    def put(n): pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*400,row*520))
    for n,a in enumerate([.0,.5,-.6,1.571,-1.571,2.7]): pg.evaluate("()=>{"+N%12+"}");cam(a,1.9,.1,-.05,.1);put(n)
    pg.evaluate("()=>{game.K.Space=1;"+N%50+"}");cam(.5,1.9,.1,.05,.1);put(6)
    pg.evaluate("()=>{game.K.Space=0;game.K.KeyW=1;"+N%70+"}")
    for n,(a,y) in enumerate([(1.571,.5),(-1.571,.5)]): cam(a,1.9,y,0,.4);put(7+n);pg.evaluate("()=>{"+N%9+"}")
    b.close()
'''
    exec(src)
O.save('m.png')
