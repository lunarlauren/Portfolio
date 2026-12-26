# long hair from both sides, behind and in front over one stroke, swimming: python3 stroll.py [page.html]
import sys
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('siren/index.html','siren/'+(sys.argv[1] if len(sys.argv)>1 else 'index.html'))
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':300,'height':200})
    from PIL import Image
    o=Image.new('RGB',(3000,800))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    pg.evaluate("()=>{Math.random=()=>.5;game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%60+"game.K.KeyW=1;"+N%60+"}")
    for c in range(10):
        for r,a in enumerate([-1.8,1.8,3.14,-.9]):
            pg.evaluate("a=>{const p=game.mer.position,b=game.mer.rotation.y,x=p.x-Math.sin(b)*.8,z=p.z-Math.cos(b)*.8,d=3.6;game.look3(x+Math.sin(b+a)*d,p.y+1.4,z+Math.cos(b+a)*d,x,p.y,z)}",a);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(c*300,r*200))
        pg.evaluate("()=>{"+N%(6 if c<7 else 45)+"}")
    o.save('m.png');b.close()
'''
exec(src)
