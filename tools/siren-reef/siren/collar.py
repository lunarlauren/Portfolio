# neck, throat and the slope into the shoulder up close: around her in front at rest (her head turns on its own), then from behind, above, below, singing and in the stroke;
# two rows per build: collar.py [index.html old.html]
import sys
from PIL import Image
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
A=sys.argv[1:] or ['index.html'];W=[];S_=420
for row,f in enumerate(A):
    src=base.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':840,'height':840})
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{Math.random=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(7);game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    O=Image.new('RGB',(S_*8,S_*2));W.append(O)
    def cam(n,a,e,d=.95,run=''):
        pg.evaluate("([a,e,d])=>{"+run+"const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(0,1.20,0).applyMatrix4(h.matrixWorld),c=Math.cos(e)*d,q=V().set(Math.sin(a)*c,1.20+Math.sin(e)*d,Math.cos(a)*c).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,d]);pg.screenshot(path='v.png');O.paste(Image.open('v.png').crop((120,120,720,720)).resize((S_,S_),Image.LANCZOS),(n%8*S_,n//8*S_))
    G="game.step(.0333);".join(['']*26)
    for n,a in enumerate([-1.571,-.9,-.5,-.2,.15,.5,.9,1.571]): cam(n,a,.1,run=N%25)
    for n,(a,e) in enumerate([(2.3,.2),(-2.3,.2),(0,.6),(.4,-.35)]): cam(8+n,a,e)
    pg.evaluate("()=>{game.K.Space=1;"+N%50+"}");cam(12,-.3,.1);cam(13,.6,.1)
    pg.evaluate("()=>{game.K.Space=0;game.K.KeyW=1;"+N%50+"}");cam(14,.6,-.2);cam(15,-.8,-.1)
    b.close()
'''
    exec(src)
o=Image.new('RGB',(S_*8,S_*2*len(W)))
for i in range(2):
    for r,w in enumerate(W):o.paste(w.crop((0,i*S_,S_*8,(i+1)*S_)),(0,(i*len(W)+r)*S_))
o.save('m.png')
