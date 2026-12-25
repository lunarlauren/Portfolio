# the menu as an iPhone shows it (3x), then the same moments up close with the panel hidden
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("viewport={'width':390,'height':780}","viewport={'width':402,'height':806},device_scale_factor=3")
src+='''
    pg.set_default_timeout(120000)
    from PIL import Image
    o=Image.new('RGB',(3000,2000));T=[3,9,15.5,23,31]
    for n in range(5):
        pg.evaluate("k=>{for(let i=0;i<k;i++){game.step(.05);game.draw(.05)}}",int((T[n]-(T[n-1] if n else 0))/.05))
        pg.screenshot(path='v.png');o.paste(Image.open('v.png').crop((0,0,1206,1300)).resize((600,647)),(n*600,0))
        if n==0:Image.open('v.png').save('ph0.png')
        pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
        pg.evaluate("n=>{const F=ZZ,p=game.mer.position,a=game.mer.rotation.y+[0,.35,.8,-.4,.15][n];game.look3(p.x+Math.sin(a)*F[0],p.y+F[1],p.z+Math.cos(a)*F[0],p.x,p.y+F[2],p.z)}",n);pg.screenshot(path='v.png');o.paste(Image.open('v.png').crop((0,300,1206,2118)).resize((600,905)),(n*600,650))
        pg.evaluate("document.querySelectorAll('style').forEach(s=>{if(s.textContent.startsWith('#start,#hud'))s.remove()})")
    o=o.crop((0,0,3000,1560));o.save('m.png');b.close()
'''
import sys
src=src.replace('ZZ','[1.75,2.0,1.95]' if len(sys.argv)>1 else '[3.6,1.9,1.35]')
exec(src)
