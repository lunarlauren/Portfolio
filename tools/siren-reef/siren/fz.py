# the face alone, large, from six angles; second row singing and blinking
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':500,'height':520},device_scale_factor=2")
src+='''
    pg.set_default_timeout(120000);from PIL import Image
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    o=Image.new('RGB',(3000,2080))
    pg.evaluate("()=>{game.setQ&&game.setQ(1);game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}for(let i=0;i<90;i++){game.step(.0333);game.draw(.0333)}}")
    for n,(a,y) in enumerate([(0,.0),(.45,.0),(-.45,.0),(.95,0),(-.95,0),(1.57,0)]):
        pg.evaluate("""([a,y])=>{game.faceU.blink.value=0;game.mer.updateMatrixWorld(true);const b=game.bones[5],m=b.matrixWorld.elements,V=game.mer.position.constructor,c=new V(0,1.45-1.235,.03).applyMatrix4(b.matrixWorld),z=new V(m[8],m[9],m[10]).normalize(),x=new V(m[0],m[1],m[2]).normalize(),q=z.multiplyScalar(Math.cos(a)).add(x.multiplyScalar(Math.sin(a)));game.look3(c.x+q.x*1.1,c.y+q.y*1.1+y,c.z+q.z*1.1,c.x,c.y,c.z)}""",[a,y])
        pg.screenshot(path='v.png');o.paste(Image.open('v.png'),((n%3)*1000,(n//3)*1040))
    o.save('m.png');b.close()
'''
exec(src)
