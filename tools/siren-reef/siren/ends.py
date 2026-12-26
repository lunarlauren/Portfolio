# ends of the long hair up close, from front three-quarter round to the other side, at four moments of treading water; last row swimming
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':330,'height':330})
    from PIL import Image
    o=Image.new('RGB',(2640,1650))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%110+"}")
    def row(r,h,d):
        for c,a in enumerate([.6,1.0,1.571,2.1,2.6,3.14,-2.3,-.9]):
            pg.evaluate("([a,h,d])=>{const p=game.mer.position,b=game.mer.rotation.y+a;game.look3(p.x+Math.sin(b)*d,p.y+h,p.z+Math.cos(b)*d,p.x,p.y+(h>0?.6:-1.0),p.z)}",[a,h,d]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(c*330,r*330))
    for r in range(4): pg.evaluate("()=>{"+N%37+"}");row(r,-.75,3.6)
    pg.evaluate("()=>{game.K.KeyW=1;"+N%60+"}");row(4,2.4,4.2)
    o.save('m.png');b.close()
'''
exec(src)
