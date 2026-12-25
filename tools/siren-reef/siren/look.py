src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark{display:none!important}')
    pg.evaluate("()=>{const a=performance.now();for(let i=0;i<50;i++){game.step(.033);game.draw(.033)}}")
    from PIL import Image
    o=Image.new('RGB',(3120,780))
    for n,(a,d,h,ty) in enumerate([(0,4.6,1.6,1.1),(.75,4.6,1.7,1.1),(1.57,4.6,1.5,1.1),(3.14,4.6,1.7,1.1),(.3,2.2,2.2,1.9),(2.4,5.5,3.2,.3),(1.2,5.5,1.6,.2)]+[(.35,0,0,0)]):
        if n==7: continue
        if n==5:
            pg.evaluate('()=>{const v=game.body.localToWorld(game.hand().position.clone());game.look3(v.x+.5,v.y+.35,v.z+1.0,v.x,v.y-.12,v.z)}');pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(7*390,0))
            pg.evaluate('()=>{game.S.mode="play";game.K.KeyW=1;for(let i=0;i<70;i++){game.step(.033);game.draw(.033)}}')
        pg.evaluate("([a,d,h,ty])=>{game.draw(.0001);const p=game.mer.position,b=game.mer.rotation.y+a;game.look3(p.x+Math.sin(b)*d,p.y+h,p.z+Math.cos(b)*d,p.x,p.y+ty,p.z)}",[a,d,h,ty]); (n==5 or n==7) and None; pg.screenshot(path='v.png'); o.paste(Image.open('v.png'),(n*390,0))
    o.save('m.png'); b.close()
'''
exec(src)
