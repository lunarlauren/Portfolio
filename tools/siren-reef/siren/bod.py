# the bodice up close, dry and treading water: front, three-quarters, both sides, then the menu camera, singing and the swim stroke
src=open('neck.py').read().split("    for n,(a,e) in")[0].replace('1.20','.84')
src+='''    for n,(a,e) in enumerate([(0,.1),(.5,.1),(-.5,.1),(.95,.1),(-.95,.1),(1.571,.05),(-1.571,.05)]): pg.evaluate("()=>{game.K.Space=1;"+N%(40 if n==0 else 9)+"}");cam(n,a,e,1.25)
    pg.evaluate("()=>{game.K.Space=0;"+N%60+"}");cam(7,-.35,.25,1.5)
    pg.evaluate("()=>{game.K.KeyW=1;"+N%50+"}");cam(8,.5,.0,1.6);cam(9,-1.2,.0,1.6)
    o.save('m.png')
\'\'\'
exec(src)
'''
exec(src)
