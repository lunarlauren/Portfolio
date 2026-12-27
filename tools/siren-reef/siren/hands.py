# her hands and cuffs very close, treading water, singing and in the stroke, two builds under each other: hands.py index.html old.html
import sys
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
from PIL import Image
A=sys.argv[1:] or ['index.html','old.html'];O=Image.new('RGB',(3600,1200*len(A)))
for row,f in enumerate(A):
    src=base.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000);o=O
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':600,'height':600})
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    # her body lifted clear of the sea for the picture, so nothing lies over the hands
    def cam(h,a,e,d=.95): pg.evaluate("([h,a,e,d])=>{const y=game.mer.position.y;game.mer.position.y+=6;game.mer.updateMatrixWorld(true);const v=game.mer.position.clone().set(0,-.10,0);game.arms[h].hand.localToWorld(v);const b=game.mer.rotation.y+a,c=Math.cos(e)*d;game.look3(v.x+Math.sin(b)*c,v.y+Math.sin(e)*d,v.z+Math.cos(b)*c,v.x,v.y,v.z);game.mer.position.y=y}",[h,a,e,d])
    n=0
    def put(): pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%6*600,row*1200+n//6*600))
    for h,a,e in [(0,0,.1),(1,.2,.35),(0,-.6,.6),(1,1.2,.3),(1,.4,1.2),(0,2.8,.4)]:
        pg.evaluate("()=>{"+N%13+"}");cam(h,a,e);put();n+=1
    pg.evaluate("()=>{game.K.Space=1;"+N%50+"}")
    for h,a,e in [(0,0,.2),(1,.8,.3)]: cam(h,a,e);put();n+=1
    pg.evaluate("()=>{game.K.Space=0;game.K.KeyW=1;"+N%50+"}")
    for h,a,e in [(0,.3,.5),(1,-.4,.7),(1,1.4,.3),(0,.2,1.2)]: pg.evaluate("()=>{"+N%9+"}");cam(h,a,e);put();n+=1
    b.close()
'''
    exec(src)
O.save('m.png')
