# how the shade on chest and flank narrows as she turns toward the light: eight close angles in small steps, treading water, builds under each other: python3 taper.py index.html old.html [sing]
import sys
P=[a for a in sys.argv[1:] if a!='sing'] or ['index.html'];SING='sing' in sys.argv
from PIL import Image
O=Image.new('RGB',(3040,560*len(P)))
for k,f in enumerate(P):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',f)
    src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':380,'height':560})
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{Math.random=()=>.5;game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}game.K.Space=SI;"+N%60+"}")
    for n,a in enumerate([.25,.35,.45,.55,.65,.75,.9,1.1]):
        pg.evaluate("a=>{const v=game.mer.position.clone(),w=v.clone();game.arms[0].up.getWorldPosition(v);game.arms[1].up.getWorldPosition(w);v.add(w).multiplyScalar(.5);v.y-=.28;const b=game.mer.rotation.y+a,d=1.35;game.look3(v.x+Math.sin(b)*d,v.y+.12,v.z+Math.cos(b)*d,v.x,v.y,v.z)}",a);pg.screenshot(path='v.png');O.paste(Image.open('v.png'),(n*380,560*KK))
    b.close()
'''.replace('KK',str(k)).replace('SI','1' if SING else '0')
    exec(src)
O.save('m.png')
