# lashes and brows up close, at rest from six sides, half shut, shut and singing, two builds under each other: python3 ink.py index.html old.html
import sys
from PIL import Image
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':400,'height':300},device_scale_factor=4")
V=[(0,1.3,0,0),(.45,1.3,0,0),(-.45,1.3,0,0),(.95,1.3,0,0),(-1.4,1.3,0,0),(.25,1.3,.5,0),(.25,1.3,1,0),(.3,1.3,0,1),(.15,2.4,0,0)]
o=Image.new('RGB',(600*len(V),450*len(sys.argv[1:])))
for r_,f in enumerate(sys.argv[1:]):
    exec(base.replace('siren/index.html','siren/'+f)+"""
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.evaluate("()=>{Math.random=()=>.5;game.setQ&&game.setQ(1);game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}for(let i=0;i<60;i++){game.step(.0333);game.draw(.0333)}}")
    for n,(a,d,bl,sg) in enumerate(V):
        pg.evaluate("([a,d,b,s])=>{game.faceU.blink.value=b;game.faceU.sing.value=s;game.mer.updateMatrixWorld(true);const B=game.bones[5],m=B.matrixWorld.elements,V=game.mer.position.constructor,c=new V(0,1.478-1.235,.05).applyMatrix4(B.matrixWorld),q=new V(m[8],m[9],m[10]).normalize().multiplyScalar(Math.cos(a)).add(new V(m[0],m[1],m[2]).normalize().multiplyScalar(Math.sin(a)));game.look3(c.x+q.x*d,c.y+q.y*d,c.z+q.z*d,c.x,c.y,c.z)}",[a,d,bl,sg])
        pg.screenshot(path='v.png');I=Image.open('v.png');o.paste(I.crop((500,375,1100,825)) if d<2 else I.resize((600,450)),(n*600,r_*450))
    b.close()
""")
o.save('m.png')
