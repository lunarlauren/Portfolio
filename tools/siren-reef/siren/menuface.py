# her face as on the menu at three moments, at phone size and close, builds under each other (menuface.py index.html old.html)
import sys
P=sys.argv[1:] or ['index.html']
from PIL import Image
O=Image.new('RGB',(2400,600*len(P)))
for k,f in enumerate(P):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',f).replace("viewport={'width':390,'height':780}","viewport={'width':402,'height':806},device_scale_factor=3")
    src+='''
    pg.set_default_timeout(120000)
    for n in range(4):
        pg.evaluate("()=>{for(let i=0;i<70;i++){game.step(.05);game.draw(.05)}}")
        pg.screenshot(path='v.png');O.paste(Image.open('v.png').crop((330,250,830,750)).resize((600,600)),(n*600,600*KK))
    b.close()
'''.replace('KK',str(k))
    exec(src)
O.save('m.png')
