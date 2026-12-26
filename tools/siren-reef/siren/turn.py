# long hair from ten sides all round, treading water at two moments, two builds under each other (old above new): python3 turn.py index.html old.html
import sys
from PIL import Image
O=Image.new('RGB',(3000,2000));A=(sys.argv[1:]+['index.html','old.html'])[:2]
for q,f in enumerate([A[1],A[0]]):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('siren/index.html','siren/'+f)
    src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':300,'height':500})
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{Math.random=()=>.5;game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%70+"}")
    for m in range(2):
        for c in range(10):
            pg.evaluate("a=>{const p=game.mer.position,b=game.mer.rotation.y+a;game.look3(p.x+Math.sin(b)*4.4,p.y+.5,p.z+Math.cos(b)*4.4,p.x,p.y+.35,p.z)}",c*.6283);pg.screenshot(path='v.png');O.paste(Image.open('v.png'),(c*300,(m*2+q)*500))
        pg.evaluate("()=>{"+N%85+"}")
    b.close()
'''
    exec(src)
O.save('m.png')
