# her singing mouth very close: from the side round to the front, a little above and below, and half open; one row per build: mouth.py [index.html old.html]
import sys
from PIL import Image
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
A=sys.argv[1:] or ['index.html'];O=Image.new('RGB',(3600,400*len(A)))
for row,f in enumerate(A):
    src=base.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':1100,'height':1100})
    pg.evaluate("()=>{for(let i=0;i<20;i++){game.step(.05);game.draw(.05)}}")
    for n,(a,e,s) in enumerate([(.5,-.2,.9),(1.0,0,1),(.6,0,1),(0,0,1),(-.6,-.25,1),(0,-.35,1),(0,.35,1),(.4,0,.75),(.4,0,.5)]):
        pg.evaluate("([a,e,s])=>{game.faceU.blink.value=0;game.faceU.sing.value=s;const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(0,1.35,.10).applyMatrix4(h.matrixWorld),q=V().set(Math.sin(a)*.95,1.35+e,.10+Math.cos(a)*.95).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,s]);pg.screenshot(path='v.png');O.paste(Image.open('v.png').crop((400,400,700,700)).resize((400,400),Image.LANCZOS),(n*400,row*400))
    b.close()
'''
    exec(src)
O.save('m.png')
