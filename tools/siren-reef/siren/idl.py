import sys
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(90000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':380,'height':560})
    from PIL import Image
    o=Image.new('RGB',(2280,1120))
    pg.evaluate("()=>{game.S.mode='play';Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}for(let i=0;i<30;i++){game.step(.05);game.draw(.05)}}")
    for n,T in enumerate([5.8,11.7,12.3,12.8,13.3,20.6]):
        pg.evaluate("T=>{game.idle.t=T-1.6;for(let i=0;i<32;i++){game.step(.05);game.draw(.05)}}",T);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*380,0))
        pg.evaluate("()=>{const p=game.mer.position,a=game.mer.rotation.y+.3;game.look3(p.x+Math.sin(a)*4.3,p.y+2,p.z+Math.cos(a)*4.3,p.x,p.y+1.05,p.z)}");pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*380,560))
        o.save('m.png')
    b.close()
'''
exec(src)
