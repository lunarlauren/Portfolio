# the intro with reefs placed on her starting spot; and the back view from above, as in play
import json
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000);from PIL import Image
    o=Image.new('RGB',(2340,780))
    sv={'hp':3,'salvage':0,'wrecks':3,'level':3,'best':3,'done':0,'up':{},'reefs':0,'placed':[[-2,-29],[-5,-33],[3,-36]]}
    pg.evaluate("()=>{for(const[x,z]of [[-2,-29],[-5,-33],[3,-36]])game.addRock(x,z,3.6)}")
    def shot(n): pg.evaluate("()=>{for(let i=0;i<60;i++){game.step(.0333);game.draw(.0333)}}");pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*390,0))
    shot(0);print(pg.evaluate("()=>{game.clearSpot();return [game.me.x,game.me.z]}"));pg.evaluate("()=>{for(let i=0;i<60;i++){game.step(.05);game.draw(.05)}}");shot(1)
    pg.evaluate("()=>{game.S.mode='play';document.querySelector('#start').hidden=true;const r=game.rocks[16];Object.assign(game.me,{x:r.x+12,z:r.z,a:-Math.PI/2});game.cy(-Math.PI/2);game.K.KeyW=1}");shot(2);shot(3)
    pg.evaluate("()=>{game.K.KeyW=0;game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60})}")
    for n,s in((4,0),(5,1)):
        pg.evaluate("s=>{game.K.ShiftLeft=s;for(let i=0;i<50;i++){game.step(.0333);game.draw(.0333)}const p=game.mer.position,h=game.mer.rotation.y+3.0;game.look3(p.x+Math.sin(h)*3.6,p.y+4.2,p.z+Math.cos(h)*3.6,p.x,p.y+.4,p.z)}",s);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*390,0))
    o.save('m.png');b.close()
'''
exec(src)
