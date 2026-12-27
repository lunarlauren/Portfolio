# what the player sees: the game's own camera on a phone (3x), standing still, setting off, swimming, turning, stopping, looking round her at rest, singing, two builds under each other
import sys
B=sys.argv[1:] or ['index.html'];R=[]
from PIL import Image
for f in B:
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("viewport={'width':390,'height':780}","viewport={'width':402,'height':806},device_scale_factor=2").replace('siren/index.html','siren/'+f)
    src+='''
    pg.set_default_timeout(120000);o=Image.new('RGB',(8*500,640));n=0
    J="k=>{for(let i=0;i<k;i++){game.step(.0333);game.draw(.0333)}}"
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}}");pg.evaluate(J,90)
    def shot():
        global n
        pg.screenshot(path='v.png');i=Image.open('v.png');p=pg.evaluate("()=>{const c=game.cam||game.camera;if(!c)return null;const v=game.mer.position.clone().project(c);return[v.x,v.y]}")
        y=int((1-(p[1] if p else -.2))*806);y=max(320,min(1612-320,y+(60)));o.paste(i.crop((152,y-320,652,y+320)),(n*500,0));n+=1
    shot();pg.evaluate("game.K.KeyW=1");pg.evaluate(J,14);shot();pg.evaluate(J,50);shot();pg.evaluate(J,12);shot();pg.evaluate("game.K.KeyD=1");pg.evaluate(J,20);shot()
    pg.evaluate("game.K.KeyD=game.K.KeyW=0");pg.evaluate(J,25);shot();pg.evaluate(J,60);shot();pg.evaluate("game.K.Space=1");pg.evaluate(J,50);shot()
    R.append(o);b.close()
'''
    exec(src)
o=Image.new('RGB',(4000,640*len(R)));[o.paste(r,(0,640*i)) for i,r in enumerate(R)];o.save('m.png')
