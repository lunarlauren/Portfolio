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
    pg.set_viewport_size({'width':400,'height':600})
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+G%60+"}")
    for n in range(8): pg.evaluate("()=>{"+G%14+"const p=game.mer.position,a=game.mer.rotation.y+Math.PI+.3;game.look3(p.x+Math.sin(a)*5,p.y+1.6,p.z+Math.cos(a)*5,p.x,p.y+.3,p.z)}");put(n,0)
    o=o.crop((0,0,3200,600))
    o.save('m.png');b.close()
'''
exec(src)
