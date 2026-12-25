# the ends of the long hair under water, from the side, three-quarter back and back, at six moments of treading water, then swimming, stopping and after a turn
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':330,'height':500})
    from PIL import Image
    o=Image.new('RGB',(2970,1500))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%110+"}")
    def row(c):
        for r,a in enumerate([1.571,2.4,3.14]):
            pg.evaluate("a=>{const p=game.mer.position,b=game.mer.rotation.y+a,d=4.6;game.look3(p.x+Math.sin(b)*d,p.y-.1,p.z+Math.cos(b)*d,p.x,p.y+.25,p.z)}",a);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(c*330,r*500))
    for c in range(6): pg.evaluate("()=>{"+N%31+"}");row(c)
    pg.evaluate("()=>{game.K.KeyW=1;"+N%50+"}");pg.evaluate("()=>{game.K.KeyD=1;"+N%14+"game.K.KeyD=0;game.K.KeyW=0;"+N%12+"}");row(6)
    pg.evaluate("()=>{"+N%25+"}");row(7);pg.evaluate("()=>{"+N%45+"}");row(8)
    o.save('m.png');b.close()
'''
exec(src)
