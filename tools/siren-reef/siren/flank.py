# her left and right flank from armpit to belt from ten angles, treading water, builds under each other (flank.py index.html old.html)
import sys
P=sys.argv[1:] or ['index.html']
from PIL import Image
O=Image.new('RGB',(3000,450*len(P)))
for k,f in enumerate(P):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',f)
    src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':300,'height':450})
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.sea&&(game.sea.visible=false);"+N%60+"}")
    for n,a in enumerate([-1.3,-.9,-.5,-.2,0,.2,.4,.6,.8,1.2]):
        pg.evaluate("()=>{"+N%7+"}");pg.evaluate("a=>{const v=game.mer.position.clone(),w=v.clone();game.arms[0].up.getWorldPosition(v);game.arms[1].up.getWorldPosition(w);v.add(w).multiplyScalar(.5);v.y-=.3;const b=game.mer.rotation.y+a,d=1.7;game.look3(v.x+Math.sin(b)*d,v.y+.4,v.z+Math.cos(b)*d,v.x,v.y,v.z)}",a);pg.screenshot(path='v.png');O.paste(Image.open('v.png'),(n*300,450*KK))
    b.close()
'''.replace('KK',str(k))
    exec(src)
O.save('m.png')
