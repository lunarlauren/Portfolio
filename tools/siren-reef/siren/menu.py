src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    from PIL import Image
    o=Image.new('RGB',(2730,780))
    for n,T in enumerate([4,5.8,11.7,12.8,20.6]):
        pg.evaluate("T=>{game.idle.t=T-1.6;for(let i=0;i<32;i++){game.step(.05);game.draw(.05)}}",T);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(n*390,0))
    pg.click('#go')
    for n,k in enumerate([1,12]):
        pg.evaluate("k=>{for(let i=0;i<k;i++){game.step(.05);game.draw(.05)}}",k);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),((5+n)*390,0))
    o.save('m.png');b.close()
'''
exec(src)
