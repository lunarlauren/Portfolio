# crown of her head, straight ahead, from both sides, above and behind, through a swim stroke, and from above at rest, two builds under each other: dome.py index.html old.html
import sys
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
from PIL import Image
A=sys.argv[1:] or ['index.html','old.html'];O=Image.new('RGB',(3600,450*len(A)))
for row,f in enumerate(A):
    src=base.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000);o=O
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';document.getElementById('start').hidden=true;game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    pg.set_viewport_size({'width':450,'height':450});pg.wait_for_timeout(500)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    # a is the way round her, e the height, both in the world, aimed at the middle of her head
    def cam(a,e,d=1.7): pg.evaluate("([a,e,d])=>{const v=game.mer.position.clone().set(0,1.6,-.03).applyMatrix4(game.head().matrixWorld),b=game.mer.rotation.y+a,c=Math.cos(e)*d;game.look3(v.x+Math.sin(b)*c,v.y+Math.sin(e)*d,v.z+Math.cos(b)*c,v.x,v.y,v.z)}",[a,e,d])
    def put(n): pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*450,row*450))
    for n,(a,e) in enumerate([(.0,.75),(3.14,.6)]): cam(a,e);put(n)
    pg.evaluate("()=>{game.K.KeyW=1;"+N%60+"}")
    for n,(a,e) in enumerate([(0,.15),(0,.5),(.7,.3),(-.7,.3),(1.571,.3),(3.14,.7)]): cam(a,e);put(2+n);pg.evaluate("()=>{"+N%8+"}")
    b.close()
'''
    exec(src)
O.save('m.png')
