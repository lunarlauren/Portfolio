# the far eye up close as she turns away, ahead and seen from above as on the menu, then blinking and singing, builds under each other (fareye.py index.html old.html)
import sys
P=sys.argv[1:] or ['index.html']
from PIL import Image
O=Image.new('RGB',(3000,1200*len(P)))
for k,f in enumerate(P):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',f).replace("'height':780}","'height':780},device_scale_factor=3")
    src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':640,'height':450})
    pg.evaluate("()=>{for(let i=0;i<20;i++){game.step(.05);game.draw(.05)}}")
    for n,(a,e,bl,sg) in enumerate([(.3,0,.12,0),(.45,0,.12,0),(.6,0,.12,0),(.75,0,.12,0),(.9,0,.12,0),(-.6,0,.12,0),(-.6,.35,.12,0),(-.75,.35,.12,0),(.6,0,.6,0),(-.6,.1,.12,1)]):
        pg.evaluate("([a,e,bl,sg])=>{game.faceU.blink.value=bl;game.faceU.gaze.value.set(0,0);game.faceU.sing.value=sg;const h=game.head(),V=()=>game.mer.position.clone(),v=V().set(0,1.46,.06).applyMatrix4(h.matrixWorld),q=V().set(Math.sin(a)*Math.cos(e)*1.5,1.46+Math.sin(e)*1.5,.06+Math.cos(a)*Math.cos(e)*1.5).applyMatrix4(h.matrixWorld);game.look3(q.x,q.y,q.z,v.x,v.y,v.z)}",[a,e,bl,sg]);pg.screenshot(path='v.png');O.paste(Image.open('v.png').crop((760,475,1160,875)).resize((600,600)),(n%5*600,1200*KK+n//5*600))
    b.close()
'''.replace('KK',str(k))
    exec(src)
O.save('m.png')
