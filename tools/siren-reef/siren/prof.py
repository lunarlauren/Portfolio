# the head large, from front to profile and from below: at rest, then singing, with eyes shut last
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':600,'height':600})
    from PIL import Image
    o=Image.new('RGB',(3000,1200))
    pg.evaluate("()=>{for(let i=0;i<20;i++){game.step(.05);game.draw(.05)}}")
    for n,(a,e,bl,s) in enumerate([(1.571,0,0,0),(-1.571,0,0,0),(1.15,0,0,0),(.75,0,0,0),(0,0,0,0),(1.571,0,0,1),(.75,0,0,1),(.75,-.5,0,0),(.4,.45,0,0),(1.0,0,1,0)]):
        pg.evaluate("([a,e,b,s])=>{game.faceU.blink.value=b;game.faceU.sing.value=s;const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(0,1.45,.05).applyMatrix4(h.matrixWorld),c=Math.cos(e)*.95,q=V().set(Math.sin(a)*c,1.45+Math.sin(e)*.95,.05+Math.cos(a)*c).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,bl,s]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%5*600,n//5*600))
    o.save('m.png')
'''
exec(src)
