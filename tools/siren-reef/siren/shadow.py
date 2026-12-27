# her face as the menu shows it, turned into the shade: twelve moments of the menu, face only, enlarged; builds under each other
import sys
from PIL import Image
B=sys.argv[1:] or ['index.html'];R=[]
for f in B:
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("viewport={'width':390,'height':780}","viewport={'width':402,'height':806},device_scale_factor=3").replace('siren/index.html','siren/'+f)
    src+='''
    pg.set_default_timeout(120000);o=Image.new('RGB',(6*500,1000))
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.evaluate("()=>{for(let i=0;i<60;i++){game.step(.05);game.draw(.05)}}")
    for n in range(12):
        pg.evaluate("()=>{for(let i=0;i<34;i++){game.step(.05);game.draw(.05)}}")
        pg.screenshot(path='v.png');o.paste(Image.open('v.png').crop((400,300,800,700)).resize((500,500),Image.LANCZOS),(n%6*500,n//6*500))
    R.append(o);b.close()
'''
    exec(src)
o=Image.new('RGB',(3000,1000*len(R)));[o.paste(r,(0,1000*i)) for i,r in enumerate(R)];o.save('m.png')
