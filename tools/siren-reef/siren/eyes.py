# her eyes up close: at rest from four sides, half shut, shut; second row singing at five moments
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':400,'height':400},device_scale_factor=1.5")
src+="""
    pg.set_default_timeout(120000);from PIL import Image
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    o=Image.new('RGB',(3000,1200))
    pg.evaluate("()=>{game.setQ&&game.setQ(1);game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}for(let i=0;i<60;i++){game.step(.0333);game.draw(.0333)}}")
    for n,(a,d,b,sing) in enumerate([(0,.85,0,0),(.5,.85,0,0),(-.8,.85,0,0),(0,3,0,0),(.1,.85,1,0),(0,.85,-1,1),(.4,.85,-1,1),(-.5,.85,-1,1),(.9,.85,-1,1),(0,3,-1,1)]):
        if n==5: pg.evaluate("()=>{game.K.Space=1;for(let i=0;i<40;i++){game.step(.0333);game.draw(.0333)}}")
        pg.evaluate("([a,d,b])=>{if(b>=0)game.faceU.blink.value=b;game.mer.updateMatrixWorld(true);const B=game.bones[5],m=B.matrixWorld.elements,V=game.mer.position.constructor,c=new V(0,1.455-1.235,.03).applyMatrix4(B.matrixWorld),q=new V(m[8],m[9],m[10]).normalize().multiplyScalar(Math.cos(a)).add(new V(m[0],m[1],m[2]).normalize().multiplyScalar(Math.sin(a)));game.look3(c.x+q.x*d,c.y+q.y*d,c.z+q.z*d,c.x,c.y,c.z)}",[a,d,b])
        pg.screenshot(path='v.png');o.paste(Image.open('v.png'),((n%5)*600,(n//5)*600));pg.wait_for_timeout(300)
    o.save('m.png')
"""
exec(src)
