# one ear up close: side, front, back, above and below, singing, then her whole face, two builds under each other: ear.py index.html old.html
import sys
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
from PIL import Image
A=sys.argv[1:] or ['index.html','old.html'];O=Image.new('RGB',(3600,900*len(A)))
for row,f in enumerate(A):
    src=base.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000);o=O
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':450,'height':450})
    pg.evaluate("()=>{for(let i=0;i<20;i++){game.step(.05);game.draw(.05)}}")
    for n,(a,e,s,x,d) in enumerate([(1.571,0,0,.17,.62),(1.0,0,0,.17,.62),(.6,0,0,.17,.62),(0,0,0,.17,.62),(-.5,0,0,.17,.62),(2.2,0,0,.17,.62),(2.8,0,0,.17,.62),(.8,.7,0,.17,.62),(.8,-.6,0,.17,.62),(1.2,0,1,.17,.62),(0,0,0,0,1.3),(-.5,.1,0,0,1.3),(.7,.1,0,0,1.3),(1.571,.1,0,0,1.3),(3.14,.1,0,0,1.6),(0,.2,1,0,3)]):
        pg.evaluate("([a,e,s,x,d])=>{game.faceU.blink.value=0;game.faceU.sing.value=s;const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(x,1.53,-.04).applyMatrix4(h.matrixWorld),c=Math.cos(e)*d,q=V().set(x+Math.sin(a)*c,1.53+Math.sin(e)*d,.05+Math.cos(a)*c).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,s,x,d]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%8*450,row*900+n//8*450))
    b.close()
'''
    exec(src)
O.save('m.png')
