# nose, lips and chin very close, from exactly the side round to the front, both sides; second row the same while singing. `muz.py [page.html]`
import sys
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',sys.argv[1] if len(sys.argv)>1 else 'index.html')
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':1100,'height':1100})
    from PIL import Image
    o=Image.new('RGB',(3000,1000))
    pg.evaluate("()=>{for(let i=0;i<20;i++){game.step(.05);game.draw(.05)}}")
    for n in range(12):
        a=[1.571,1.25,.9,.45,0,-1.571][n%6]
        pg.evaluate("([a,s])=>{game.faceU.blink.value=0;game.faceU.sing.value=s;const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(0,1.37,.10).applyMatrix4(h.matrixWorld),q=V().set(Math.sin(a)*.95,1.37,.10+Math.cos(a)*.95).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,n//6]);pg.screenshot(path='v.png');o.paste(Image.open('v.png').crop((400,430,730,760)).resize((500,500),Image.LANCZOS),(n%6*500,n//6*500))
    o.save('m.png');b.close()
'''
exec(src)
