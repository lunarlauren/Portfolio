# a ship from ahead, the side and astern, and the flagship
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':600,'height':600})
    from PIL import Image
    o=Image.new('RGB',(2400,600));print(pg.evaluate("Object.keys(game).join()"))
    pg.evaluate("()=>{for(let i=0;i<5;i++){game.step(.05);game.draw(.05)}}")
    for n,a in enumerate([.5,1.6,2.8,-.6]):
        pg.evaluate("a=>{const s=game.ships[0],g=s.g,p=g.position,b=g.rotation.y+a;game.look3(p.x+Math.sin(b)*19,p.y+9,p.z+Math.cos(b)*19,p.x,p.y+6,p.z)}",a);pg.screenshot(path='v.png');o.paste(Image.open('v.png').resize((600,600)),(n*600,0))
    o.save('m.png');b.close()
'''
exec(src)
