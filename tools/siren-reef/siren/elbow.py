# her arms up close: treading water (front, side, back, above), singing, and the swim stroke from in front and above
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':500,'height':450})
    from PIL import Image
    o=Image.new('RGB',(3000,1800))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"}")
    def cam(h,a,e,d): pg.evaluate("([h,a,e,d])=>{const v=game.mer.position.clone(),u=v.clone(),A=game.arms[h];A.lo.getWorldPosition(v);const b=game.mer.rotation.y+a;game.look3(v.x+Math.sin(b)*d*Math.cos(e),v.y+Math.sin(e)*d,v.z+Math.cos(b)*d*Math.cos(e),v.x,v.y,v.z)}",[h,a,e,d])
    def put(n): pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%6*500,n//6*450))
    for n,(h,a,e) in enumerate([(0,-.2,.3),(1,.2,.3),(1,1.4,.25),(0,2.6,.4),(1,.6,.8),(0,0,.1)]):
        pg.evaluate("()=>{"+N%14+"}");cam(h,a,e,1.9);put(n)
    pg.evaluate("()=>{game.K.Space=1;"+N%50+"}")
    for n,(h,a,e) in enumerate([(0,.2,.3),(1,.2,.3),(1,1.2,.2)]): cam(h,a,e,1.9);put(6+n)
    pg.evaluate("()=>{game.K.Space=0;game.K.KeyW=1;"+N%50+"}")
    for n in range(15):
        pg.evaluate("()=>{"+N%5+"}")
        pg.evaluate("n=>{const p=game.mer.position,a=game.me.a+[.15,.9,0][n],s=Math.sin(a),c=Math.cos(a),A=game.me.a;const fx=p.x+Math.sin(A)*.9,fz=p.z+Math.cos(A)*.9;game.look3(fx+s*[3,2.9,.1][n],p.y+[1.6,.9,3.6][n],fz+c*[3,2.9,.1][n],fx,p.y+.1,fz)}",n%3);put(9+n)
    o.save('m.png')
'''
exec(src)
