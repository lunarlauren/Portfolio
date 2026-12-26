# where the front hair meets the ear, up close, two builds under each other: python3 temple.py index.html old.html
import sys
from PIL import Image
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
o=Image.new('RGB',(3000,500*len(sys.argv[1:])))
for r_,f in enumerate(sys.argv[1:]):
    exec(base.replace('siren/index.html','siren/'+f)+'''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':500,'height':500})
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}for(let i=0;i<60;i++){game.step(.0333);game.draw(.0333)}}")
    for n,(a,e) in enumerate([(.9,.05),(1.4,.1),(1.9,.05),(-.9,.05),(-1.4,.35),(-1.9,-.15)]):
        pg.evaluate("([a,e,d])=>{const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(Math.sign(a)*.08,1.50,.03).applyMatrix4(h.matrixWorld),c=Math.cos(e)*d,q=V().set(Math.sign(a)*.08+Math.sin(a)*c,1.50+Math.sin(e)*d,.03+Math.cos(a)*c).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,.62]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*500,r_*500))
    b.close()
''')
o.save('m.png')
