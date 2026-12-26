# her tail fins up close: treading water from behind, side, front and above, then through the swim stroke, a turn, a dive, and two phone views as in play
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':500,'height':460}").replace('siren/index.html','siren/'+(__import__('sys').argv+['index.html'])[1])
src+='''
    pg.set_default_timeout(120000)
    from PIL import Image
    o=Image.new('RGB',(3000,1840));n=0
    J="k=>{for(let i=0;i<k;i++){game.step(.033);game.draw(.033)}}"
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.evaluate("()=>{game.S.mode='play';Object.assign(game.me,{x:-2,z:-40});for(const q of game.rocks.concat(game.ships))q.g.visible=false}")
    def look(a,h,d,up=0):
        global n
        pg.evaluate("([a,h,d,up])=>{const c=FIN(),b=game.mer.rotation.y+a;game.look3(c.x+Math.sin(b)*d,Math.max(c.y+h,up?.35:-99),c.z+Math.cos(b)*d,c.x,c.y,c.z)}",[a,h,d,up])
        pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%6*500,n//6*460));n+=1
    pg.evaluate("()=>{window.FIN=()=>{const a=game.tl.f[0].p[4],b=game.tl.f[1].p[4];return{x:(a.x+b.x)/2,y:(a.y+b.y)/2,z:(a.z+b.z)/2}}}")
    pg.evaluate(J,60)
    look(3.14,.6,3.2);look(2.4,.7,3.2);look(1.57,.2,3.2);pg.evaluate(J,14);look(1.57,.2,3.2);look(3.14,2.8,1.2);look(.6,.6,3.4)
    pg.evaluate("()=>{game.K.KeyW=1}");pg.evaluate(J,70)
    look(3.14,1.6,3.);pg.evaluate(J,8);look(3.14,1.6,3.);pg.evaluate(J,8);look(2.3,1.2,3.);pg.evaluate(J,8);look(1.57,.5,3.);pg.evaluate(J,8);look(3.14,3.2,.6);pg.evaluate(J,8);look(3.9,1.0,3.)
    pg.evaluate("()=>{game.K.KeyD=1}");pg.evaluate(J,16);look(3.14,1.6,3.);look(1.8,.8,3.);pg.evaluate("()=>{game.K.KeyW=game.K.KeyD=0;game.K.Shift=game.K.ShiftLeft=1}");pg.evaluate(J,14);look(1.57,.2,3.);look(2.6,.6,3.)
    pg.evaluate("()=>{game.K.Shift=game.K.ShiftLeft=0;game.K.KeyW=1}");pg.evaluate(J,50)
    for k in range(2):
        pg.evaluate(J,9);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n%6*500,n//6*460));n+=1
    o=o.crop((0,0,3000,(n+5)//6*460));o.save('m.png');b.close()
'''
exec(src)
