# scalloped edge of neckline and sleeves very close, all round each arm and across the chest, treading water, singing and in the stroke, two builds under each other (cuff.py index.html old.html)
import sys
P=sys.argv[1:] or ['index.html']
from PIL import Image
O=Image.new('RGB',(3200,1500*len(P)))
for k,f in enumerate(P):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',f)
    src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':400,'height':500})
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.sea&&(game.sea.visible=false);"+N%60+"}")
    L="([h,a,e,d])=>{const v=game.mer.position.clone();if(h<2)game.arms[h].up.getWorldPosition(v);else{const w=v.clone();game.arms[0].up.getWorldPosition(v);game.arms[1].up.getWorldPosition(w);v.add(w).multiplyScalar(.5)}v.y-=.12;const b=game.mer.rotation.y+a;game.look3(v.x+Math.sin(b)*d*Math.cos(e),v.y+Math.sin(e)*d,v.z+Math.cos(b)*d*Math.cos(e),v.x,v.y,v.z)}"
    for h in range(2):
        s=1 if h else -1
        for n,a in enumerate([0,.35,.75,1.2,1.7,2.4,3.1,-.6]):
            pg.evaluate("()=>{"+N%7+"}");pg.evaluate(L,[h,a*s,.2,1.0]);pg.screenshot(path='v.png');O.paste(Image.open('v.png'),(n*400,(3*KK+h)*500))
    for n,a in enumerate([0,.4,-.4,.9,-.9,3.1,0,.5]):
        if n==6: pg.evaluate("()=>{game.S.mode='play';game.K.Space=1;"+N%50+"}")
        pg.evaluate("()=>{"+N%7+"}");pg.evaluate(L,[2,a,.15,1.5]);pg.screenshot(path='v.png');O.paste(Image.open('v.png'),(n*400,(3*KK+2)*500))
    b.close()
'''.replace('KK',str(k))
    exec(src)
O.save('m.png')
