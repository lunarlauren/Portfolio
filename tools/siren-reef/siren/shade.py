# the drawn shade on the long hair: back, both sides and three-quarter at rest, swimming from behind and above, then two phone screens as they are in play
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    from PIL import Image
    o=Image.new('RGB',(3000,1400))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';document.getElementById('start').hidden=true;game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    def put(n): pg.screenshot(path='v.png');o.paste(Image.open('v.png').resize((500,700)) if n in(10,11) else Image.open('v.png'),(n%6*500,n//6*700))
    pg.set_viewport_size({'width':500,'height':700})
    pg.wait_for_timeout(400);pg.evaluate("()=>{"+N%5+"}");put(10);pg.evaluate("()=>{game.K.KeyW=1;"+N%60+"}");put(11);pg.evaluate("()=>{game.K.KeyW=0;"+N%90+"}")
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    def cam(a,d,y,ty): pg.evaluate("([a,d,y,ty])=>{const p=game.mer.position,b=game.mer.rotation.y+a;game.look3(p.x+Math.sin(b)*d,p.y+y,p.z+Math.cos(b)*d,p.x,p.y+ty,p.z)}",[a,d,y,ty])
    for n,(a,d,y,ty) in enumerate([(3.14,2.7,1.6,1.1),(2.3,2.7,1.6,1.1),(-2.0,2.7,1.6,1.1),(1.45,2.7,1.6,1.1),(.5,2.7,1.6,1.1),(0,2.7,1.6,1.1)]):
        pg.evaluate("()=>{"+N%14+"}");cam(a,d,y,ty);put(n)
    pg.evaluate("()=>{game.K.KeyW=1;"+N%60+"}")
    for n,(a,d,y,ty) in enumerate([(3.14,2.6,2.6,.1),(2.5,2.8,2.2,.1),(-1.8,3.4,1.4,0),(.4,3.2,2,0)]): cam(a,d,y,ty);put(6+n);pg.evaluate("()=>{"+N%9+"}")
    o.save('m.png')
'''
exec(src)
