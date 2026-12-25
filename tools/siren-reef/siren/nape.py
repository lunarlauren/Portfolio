# back of the head and nape through one full swim stroke, from behind and above (top) and the side (bottom)
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':300,'height':330})
    from PIL import Image
    o=Image.new('RGB',(3000,660))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%90+"game.K.KeyW=1;"+N%60+"}")
    for c in range(10):
        pg.evaluate("()=>{"+N%6+"}")
        for r,(a,d,y,ty) in enumerate([(3.14,1.5,1.4,-.05),(1.571,2.2,.5,0)]):
            pg.evaluate("([a,d,y,ty])=>{const h=game.head().matrixWorld,v=game.mer.position.clone().set(0,1.4,-.1).applyMatrix4(h),b=game.mer.rotation.y+a,k=-.35,q=game.mer.rotation.y;v.x+=Math.sin(q)*k;v.z+=Math.cos(q)*k;game.look3(v.x+Math.sin(b)*d,v.y+y,v.z+Math.cos(b)*d,v.x,v.y+ty,v.z)}",[a,d,y,ty]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(c*300,r*330))
    o.save('m.png');b.close()
'''
exec(src)
