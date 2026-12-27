# scales where the suit ends on the tail, very close, lifted out of the sea, treading water and in the stroke: seam.py index.html [old.html]
import sys
from PIL import Image
S=[a for a in sys.argv[1:]] or ['index.html'];base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
o=Image.new('RGB',(3600,600*len(S)))
for row,pgname in enumerate(S):
    src=base.replace('siren/index.html','siren/'+pgname)+"""
    pg.set_default_timeout(120000);pg.set_viewport_size({'width':600,'height':600})
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}for(let i=0;i<60;i++){game.step(.0333);game.draw(.0333)}}")
    for n,(a,k,go) in enumerate([(0,0,0),(.8,14,0),(-.8,14,0),(3.1,14,0),(1.57,20,1),(3.1,9,1)]):
        pg.evaluate("([k,go])=>{game.K.KeyW=go;for(let i=0;i<k*(go?3:1);i++){game.step(.0333);game.draw(.0333)}}",[k,go])
        pg.evaluate("a=>{let w=null;game.mer.parent.traverse(o=>{if(o.isMesh&&o.material&&o.material.transparent&&o.geometry.attributes.position.count>3000&&!o.isSkinnedMesh)w=o});game.mer.updateMatrixWorld(true);const B=game.bones[6].parent||game.mer,V=game.mer.position.constructor,m=game.bones[6].matrixWorld.elements,c=new V(0,-.45,0).applyMatrix4(game.bones[6].matrixWorld),q=new V(m[8],m[9],m[10]).normalize().multiplyScalar(Math.cos(a)).add(new V(m[0],m[1],m[2]).normalize().multiplyScalar(Math.sin(a)));c.y+=LIFT;game.mer.position.y+=LIFT;game.mer.updateMatrixWorld(true);const d=1.9;game.look3(c.x+q.x*d,c.y+q.y*d,c.z+q.z*d,c.x,c.y,c.z);game.mer.position.y-=LIFT}".replace('LIFT','2.2'),a)
        pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*600,row*600))
    b.close()
"""
    exec(src)
o.save('m.png')
