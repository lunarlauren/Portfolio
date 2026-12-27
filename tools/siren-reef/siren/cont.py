# outline and planes of her face from ten angles, two builds under each other (cont.py index.html old.html)
import sys
P=sys.argv[1:] or ['index.html']
from PIL import Image
O=Image.new('RGB',(2400,960*len(P)))
for k,f in enumerate(P):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',f).replace("m.type=='error' and","0 and").replace("'height':780}","'height':780},device_scale_factor=3")
    src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':640,'height':450})
    pg.evaluate("()=>{for(let i=0;i<20;i++){game.step(.05);game.draw(.05)}}")
    for n,(a,e,bl) in enumerate([(0,0,0),(.35,0,0),(.6,0,0),(1.57,0,0),(1.0,0,0),(-.35,0,0),(-.6,0,0),(-.8,0,0),(-1.05,.25,0),(-.7,0,1)]):
        pg.evaluate("([a,e,bl])=>{game.faceU.blink.value=bl;game.faceU.gaze.value.set(0,0);game.faceU.sing.value=0;const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(0,1.43,.04).applyMatrix4(h.matrixWorld),q=V().set(Math.sin(a)*Math.cos(e)*.95,1.43+Math.sin(e)*.95,.04+Math.cos(a)*Math.cos(e)*.95).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,bl]);pg.screenshot(path='v.png');O.paste(Image.open('v.png').crop((480,120,1320,960)).resize((480,480)),(n%5*480,960*KK+n//5*480))
    b.close()
'''.replace('KK',str(k))
    exec(src)
O.save('m.png')
