src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(90000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':400,'height':300})
    from PIL import Image
    o=Image.new('RGB',(3200,1800))
    def cam(x,y,z,ty=-.2,back=1.6):
        pg.evaluate("([x,y,z,ty,k])=>{const p=game.mer.position,a=game.me.a,s=Math.sin(a),c=Math.cos(a);game.look3(p.x+s*z+c*x-s*k,p.y+y,p.z+c*z-s*x-c*k,p.x-s*k,p.y+ty,p.z-c*k)}",[x,y,z,ty,back])
    def put(c,r): pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(c*400,r*300))
    G="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}game.K.KeyW=1;"+G%70+"}")
    amp=pg.evaluate("()=>{const r=[],f=[];for(let i=0;i<60;i++){game.step(.0333);game.draw(.0333);r.push(game.tl.l[15].y);f.push(game.tl.f[0].l[8].y)}const pp=a=>(Math.max(...a)-Math.min(...a)).toFixed(2);let z=0;const m=r.reduce((a,b)=>a+b)/60;for(let i=1;i<60;i++)if((r[i]-m)*(r[i-1]-m)<0)z++;return 'tail p2p '+pp(r)+' fin '+pp(f)+' beats/s '+(z/2/2).toFixed(2)+' len 5.6'}"); print(amp)
    for n in range(8): cam(7.2,.9,0,-.2,2.2); put(n,0); pg.evaluate("()=>{"+G%2+"}")
    pg.evaluate("()=>{game.K.KeyD=1}")
    for n in range(4): pg.evaluate("()=>{"+G%7+"}"); cam(0,8.5,-.5,0,2.0); put(n,1)
    pg.evaluate("()=>{game.K.KeyD=0;game.K.KeyW=0}")
    for n in range(4): pg.evaluate("()=>{"+G%[3,5,9,16][n]+"}"); cam(7.2,.9,0,-.4,1.2); put(4+n,1)
    pg.evaluate("()=>{game.idle.t=0;"+G%40+"}")
    for n in range(8): pg.evaluate("()=>{game.idle.t=1;"+G%11+"}"); cam(6.4,.6,0,-.7,.9); put(n,2)
    pg.evaluate("()=>{game.K.ShiftLeft=1;game.K.KeyW=1}")
    for n in range(4): pg.evaluate("()=>{"+G%6+"}"); cam(7.2,.5,0,-.4,1.8); put(n,3)
    pg.evaluate("()=>{game.K.ShiftLeft=0;game.K.KeyW=0;game.K.Space=1;"+G%30+"}")
    for n in range(4): pg.evaluate("()=>{"+G%9+"}"); cam(5.2,.8,2.6,-.1,.3); put(4+n,3)
    pg.evaluate("()=>{game.K.Space=0;"+G%20+"}")
    for n,T in enumerate([5,12.0,12.9,17.0,17.8,18.6,19.4,20.6]):
        pg.evaluate("T=>{game.idle.t=T-.9;"+G%27+"}",T)
        pg.evaluate("n=>{const p=game.mer.position,a=game.mer.rotation.y+(n>4?2.6:.35);game.look3(p.x+Math.sin(a)*2.9,p.y+2.1,p.z+Math.cos(a)*2.9,p.x,p.y+1.6,p.z)}",n);put(n,4)
    pg.evaluate("()=>{game.K.KeyW=1;"+G%45+"}")
    for n in range(8): pg.evaluate("()=>{"+G%4+"}"); cam(1.6,3.0,3.6,.1,-.6); put(n,5)
    o.save('m.png');b.close()
'''
exec(src)
