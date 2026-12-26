# the long hair from exactly the side and from the three-quarter back over one slow wave: treading water (first two rows), swimming (third), singing (last picture)
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':330,'height':500})
    from PIL import Image
    o=Image.new('RGB',(2640,1500))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%110+"}")
    def cam(c,r,a,d,y,ty):
        pg.evaluate("([a,d,y,ty])=>{const p=game.mer.position,b=game.mer.rotation.y+a;game.look3(p.x+Math.sin(b)*d,p.y+y,p.z+Math.cos(b)*d,p.x,p.y+ty,p.z)}",[a,d,y,ty]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(c*330,r*500))
    for c in range(8): pg.evaluate("()=>{"+N%24+"}");cam(c,0,1.571,5.4,.9,.7);cam(c,1,2.5,5.4,.9,.7)
    pg.evaluate("()=>{game.K.KeyW=1;"+N%60+"}")
    for c in range(6): pg.evaluate("()=>{"+N%18+"}");cam(c,2,1.571 if c<4 else 2.7,5.4,1.6,0)
    pg.evaluate("()=>{game.K.KeyW=0;"+N%80+"game.K.Space=1;"+N%40+"}");cam(6,2,1.571,5.4,1.2,.9);cam(7,2,.6,5.4,1.2,.9)
    o.save('m.png');b.close()
'''
exec(src)
