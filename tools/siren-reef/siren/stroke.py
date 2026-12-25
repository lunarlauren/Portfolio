src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':380,'height':330})
    from PIL import Image
    o=Image.new('RGB',(3040,990))
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}game.K.KeyW=1;for(let i=0;i<100;i++){game.step(.0333);game.draw(.0333)}}")
    for n in range(4):
        for row,(x,y,z) in enumerate([(0,3.6,-5.5),(5.5,1.2,1.5),(1.5,3.0,5.8)]):
            pg.evaluate("([x,y,z])=>{const p=game.mer.position,a=game.me.a,s=Math.sin(a),c=Math.cos(a);game.look3(p.x+s*z+c*x,p.y+y,p.z+c*z-s*x,p.x+s*.2,p.y-.1,p.z+c*.2)}",[x,y,z]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*380,row*330))
        pg.evaluate("()=>{for(let i=0;i<10;i++){game.step(.0357);game.draw(.0357)}}")
    o.save('m.png');b.close()
'''
exec(src)
