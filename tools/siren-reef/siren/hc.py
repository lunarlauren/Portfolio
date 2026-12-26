# hair cost in ms a frame, builds in turn: python3 hc.py index.html old.html
import sys,statistics as st
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0];res={}
for k in range(6):
    for f in (sys.argv[1:] if k%2 else sys.argv[:0:-1]):
        exec(base.replace('siren/index.html','siren/'+f).replace("m.type=='error' and","False and")+'''
    pg.evaluate("()=>{game.S.mode='play';for(let i=0;i<20;i++){game.step(.033);game.draw(.033)}}")
    v=pg.evaluate("()=>{for(let i=0;i<300;i++)game.hair(1/60,i/60);const a=performance.now();for(let i=0;i<900;i++)game.hair(1/60,5+i/60);return (performance.now()-a)/900}")
    res.setdefault(f,[]).append(v);b.close()
''')
for f in res:print(f,[round(x,3) for x in res[f]],'median',round(st.median(res[f]),3))
