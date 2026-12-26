# face (top) and the back of the hair (bottom), up close; arg 1 = page
import sys
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('siren/index.html','siren/'+(sys.argv[1] if len(sys.argv)>1 else 'index.html'))
src+='''
    pg.set_default_timeout(120000);from PIL import Image
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':400,'height':440});o=Image.new('RGB',(3200,1000))
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}for(let i=0;i<90;i++){game.step(.0333);game.draw(.0333)}}")
    A=[0,.35,.75,1.2,1.57,-.35,-.75,-1.57]
    for n,a in enumerate(A):
        pg.evaluate("""a=>{game.mer.updateMatrixWorld(true);const b=game.bones[5],m=b.matrixWorld.elements,V=game.mer.position.constructor,c=new V(0,1.43-1.235,.03).applyMatrix4(b.matrixWorld),q=new V(m[8],0,m[10]).normalize(),h=Math.atan2(q.x,q.z)+a;game.look3(c.x+Math.sin(h)*1.45,c.y+.05,c.z+Math.cos(h)*1.45,c.x,c.y,c.z)}""",a)
        pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*400,0))
    pg.set_viewport_size({'width':400,'height':550})
    for n,(a,s) in enumerate([(3.14,0),(2.7,0),(2.2,0),(1.57,0),(3.14,1),(2.6,1),(3.14,2),(2.4,2)]):
        pg.evaluate("s=>{game.K.KeyW=s===2?1:0;game.K.Space=s===1?1:0;for(let i=0;i<34;i++){game.step(.0333);game.draw(.0333)}}",s)
        pg.evaluate("a=>{const p=game.mer.position,h=game.mer.rotation.y+a;game.look3(p.x+Math.sin(h)*4.4,p.y+1.9,p.z+Math.cos(h)*4.4,p.x,p.y+.55,p.z)}",a)
        pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*400,445))
    o.save('m.png');b.close()
'''
exec(src)
