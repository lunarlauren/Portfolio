# cost of one frame in ms, new and old build in turn: python3 cost.py index.html old.html
import sys,statistics as st
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':1280,'height':720}")
res={}
for k in range(6):
    for f in (sys.argv[1:] if k%2 else sys.argv[:0:-1]):
        exec(base.replace('siren/index.html','siren/'+f).replace("m.type=='error' and","False and")+'''
    pg.set_default_timeout(120000)
    v=pg.evaluate("""()=>{game.S.mode='play';game.K.KeyW=1;const gl=document.querySelector('canvas').getContext('webgl2')||document.querySelector('canvas').getContext('webgl'),b=new Uint8Array(4),r=()=>gl&&gl.readPixels(0,0,1,1,6408,5121,b);const T=[];for(let i=0;i<70;i++){const a=performance.now();game.step(.033);game.draw(.033);r();if(i>14)T.push(performance.now()-a)}T.sort((a,b)=>a-b);return T[T.length>>1]}""")
    res.setdefault(f,[]).append(v);b.close()
''')
for f in res:print(f,[round(x,1) for x in res[f]],'median',round(st.median(res[f]),1))
