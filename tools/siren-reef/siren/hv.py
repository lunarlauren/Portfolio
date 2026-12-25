# the long hair at rest and swimming: profile both sides, three-quarter back, back, and its tips under water
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':500,'height':700})
    from PIL import Image
    o=Image.new('RGB',(3000,1400))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    def cam(a,d,y,ty): pg.evaluate("([a,d,y,ty])=>{const p=game.mer.position,b=game.mer.rotation.y+a;game.look3(p.x+Math.sin(b)*d,p.y+y,p.z+Math.cos(b)*d,p.x,p.y+ty,p.z)}",[a,d,y,ty])
    def put(n): pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%6*500,n//6*700))
    for n,(a,d,y,ty) in enumerate([(1.571,3,1.7,1.5),(-1.571,3,1.7,1.5),(2.3,3,1.8,1.5),(3.14,3,1.8,1.5),(.9,3,1.7,1.5),(1.571,5.5,.9,.2),(-1.571,5.5,.9,.2),(2.5,5.5,1,.2)]):
        pg.evaluate("()=>{"+N%12+"}");cam(a,d,y,ty);put(n)
    pg.evaluate("()=>{game.K.KeyW=1;"+N%60+"}")
    for n,(a,d,y,ty) in enumerate([(1.571,4.5,.9,0),(2.6,4.5,2.4,0),(3.14,4,3.2,0)]): cam(a,d,y,ty);put(8+n)
    pg.evaluate("()=>{game.K.KeyW=0;game.K.Space=1;"+N%50+"}");cam(1.2,4.5,1.4,.8);put(11)
    o.save('m.png')
'''
exec(src)
