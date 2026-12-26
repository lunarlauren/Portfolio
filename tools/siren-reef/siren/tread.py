src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    from PIL import Image
    pg.set_viewport_size({'width':390,'height':780});o=Image.new('RGB',(3120,1480))
    pg.evaluate("()=>{for(let i=0;i<60;i++){game.step(.05);game.draw(.05)}}")
    for n in range(4): pg.evaluate("()=>{for(let i=0;i<18;i++){game.step(.0333);game.draw(.0333)}}");pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*390,0))
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}for(let i=0;i<120;i++){game.step(.0333);game.draw(.0333)}}")
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(4*390,0))
    pg.set_viewport_size({'width':390,'height':350});pg.wait_for_timeout(500)
    for r in range(2):
        for n in range(8):
            pg.evaluate("([r,n])=>{for(let i=0;i<9;i++){game.step(.0333);game.draw(.0333)}const p=game.mer.position,a=game.mer.rotation.y+(r?1.57:.2),d=5.2;game.look3(p.x+Math.sin(a)*d,p.y+(r?.4:1.9),p.z+Math.cos(a)*d,p.x,p.y+(r?-.6:.4),p.z)}",[r,n]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*390,780+r*350))
    pg.evaluate("()=>{game.K.Space=1;for(let i=0;i<50;i++){game.step(.0333);game.draw(.0333)}const p=game.mer.position,a=game.mer.rotation.y+.4;game.look3(p.x+Math.sin(a)*5,p.y+1.9,p.z+Math.cos(a)*5,p.x,p.y+.6,p.z)}");pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(5*390,0))
    o.save('m.png');b.close()
'''
exec(src)
