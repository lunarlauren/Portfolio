# her nose up close from eleven sides (front, both three-quarters, both profiles, above, below), singing, and the face at phone size; one row per build: nose.py [index.html old.html]
import sys
from PIL import Image
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
A=sys.argv[1:] or ['index.html'];W=[];S_=400
for f in A:
    src=base.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':900,'height':900})
    O=Image.new('RGB',(S_*7,S_*2));W.append(O)
    pg.evaluate("()=>{for(let i=0;i<20;i++){game.step(.05);game.draw(.05)}}")
    for n,(a,e,s,z) in enumerate([(0,0,0,1),(.3,0,0,1),(.6,0,0,1),(.9,0,0,1),(1.571,0,0,1),(.45,.45,0,1),(.45,-.35,0,1),(-.3,0,0,1),(-.6,0,0,1),(-.9,0,0,1),(-1.571,0,0,1),(-.45,.45,0,1),(0,.05,1,1),(.45,.1,0,3)]):
        pg.evaluate("([a,e,s])=>{game.faceU.blink.value=0;game.faceU.sing.value=s;const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(0,1.405,.10).applyMatrix4(h.matrixWorld),c=Math.cos(e)*.95,q=V().set(Math.sin(a)*c,1.405+Math.sin(e)*.95,.10+Math.cos(a)*c).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,s]);pg.screenshot(path='v.png');r=165 if z==1 else 420
        O.paste(Image.open('v.png').crop((450-r,450-r,450+r,450+r)).resize((S_,S_),Image.LANCZOS),(n%7*S_,n//7*S_))
    b.close()
'''
    exec(src)
o=Image.new('RGB',(S_*7,S_*2*len(W)))
for r,w in enumerate(W):o.paste(w,(0,r*S_*2))
o.save('m.png')
