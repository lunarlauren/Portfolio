# sleeves up close from the front as on the menu: top edge, armpit, shade and elbow of both arms, treading water, two builds under each other (slv.py index.html old.html)
import sys
P=sys.argv[1:] or ['index.html']
from PIL import Image
O=Image.new('RGB',(3000,1200*len(P)))
for k,f in enumerate(P):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',f)
    src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':500,'height':600})
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{game.sea&&(game.sea.visible=false);"+N%60+"}")
    for n in range(6):
        pg.evaluate("()=>{"+N%17+"}")
        for h in range(2):
            pg.evaluate("([h,a,e,d])=>{const v=game.mer.position.clone(),A=game.arms[h];A.lo.getWorldPosition(v);const b=game.mer.rotation.y+a;game.look3(v.x+Math.sin(b)*d*Math.cos(e),v.y+.12+Math.sin(e)*d,v.z+Math.cos(b)*d*Math.cos(e),v.x,v.y+.12,v.z)}",[h,[0,.35,.8,-.4,.15,-.8][n],.2,1.25]);pg.screenshot(path='v.png');O.paste(Image.open('v.png'),(n*500,(2*KK+h)*600))
    b.close()
'''.replace('KK',str(k))
    exec(src)
O.save('m.png')
