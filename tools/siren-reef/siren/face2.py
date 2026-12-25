src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':480,'height':600})
    from PIL import Image
    o=Image.new('RGB',(2400,1200))
    pg.evaluate("()=>{for(let i=0;i<20;i++){game.step(.05);game.draw(.05)}}")
    for n,(a,d,b,s) in enumerate([(0,1.35,0,0),(.6,1.35,0,0),(1.4,1.35,0,0),(.2,1.35,1,0),(-.4,1.35,.34,1)]):
        for row,zz in enumerate([1,2.6]):
            pg.evaluate("([a,d,b,s])=>{game.faceU.blink.value=b;game.faceU.sing.value=s;const h=game.head(),v=game.mer.position.clone().set(0,1.47,.0).applyMatrix4(h.matrixWorld),f=game.mer.position.clone().set(0,1.47,1).applyMatrix4(h.matrixWorld).sub(v),g=Math.atan2(f.x,f.z)+a;game.look3(v.x+Math.sin(g)*d,v.y+.12*d,v.z+Math.cos(g)*d,v.x,v.y-(d>2?.55:0),v.z)}",[a,d*zz,b,s]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*480,row*600))
    o.save('m.png');b.close()
'''
src=src.replace("b.close()\n'''","")
exec(src)
