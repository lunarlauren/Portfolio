# outline of her arms at the size of a phone's own pixels, two builds under each other: python3 arms.py index.html old.html (treading water, singing, stroke)
import sys
from PIL import Image
O=Image.new('RGB',(7000,2400*len(sys.argv[1:])));BASE=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':500,'height':600},device_scale_factor=2")
for R,f in enumerate(sys.argv[1:]):
    src=BASE.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    S=[(0,.3,2.3),(.5,.3,2.3),(1.1,.25,2.3),(1.6,.2,2.3),(2.5,.35,2.3),(-.6,.3,2.3),(-1.3,.2,2.3),(0,.25,2.3),(.7,.2,2.3),(0,.45,2.6),(.8,.3,2.6),(0,.45,2.6),(.8,.3,2.6),(0,.45,2.6)]
    for n,(a,e,d) in enumerate(S):
        if n==7:pg.evaluate("()=>{game.K.Space=1;"+N%50+"}")
        if n==9:pg.evaluate("()=>{game.K.Space=0;game.K.KeyW=1;"+N%50+"}")
        pg.evaluate("()=>{"+N%(9 if n<9 else 7)+"}")
        pg.evaluate("([a,e,d,w])=>{const p=game.mer.position,b=(w?game.me.a:game.mer.rotation.y)+a,q=w?.8:0,x=p.x+Math.sin(game.me.a)*q,z=p.z+Math.cos(game.me.a)*q,y=p.y+(w?.1:.85);game.look3(x+Math.sin(b)*d*Math.cos(e),y+Math.sin(e)*d,z+Math.cos(b)*d*Math.cos(e),x,y,z)}",[a,e,d,n>8])
        pg.screenshot(path='v.png');O.paste(Image.open('v.png'),(n%7*1000,R*2400+n//7*1200))
    b.close()
'''
    exec(src)
O.save('m.png')
