# two builds in the same browser, blocks of frames in turn (ABBA), so a busy machine hits both alike: duel.py index.html old.html. Prints ms a frame and the paired difference with its error
import sys,statistics as st
base=open('t.py').read().split("    pg.on('pageerror'")[0]
exec(base+'''
    P=[]
    for f in sys.argv[1:3]:
        pg=b.new_page(viewport={'width':1280,'height':720});pg.set_default_timeout(120000);pg.on('pageerror',lambda e:print('ERR',e));pg.add_init_script('window.__stop=1')
        pg.add_init_script('{let a=1;Math.random=()=>{a=(a*16807)%2147483647;return a/2147483647}}')
        pg.route('**/*',lambda r: r.fulfill(path='x/package/build/three.min.js',content_type='text/javascript') if 'three' in r.request.url else (r.continue_() if r.request.url.startswith('file') else r.abort()))
        pg.goto('file:///home/claude/siren/'+f);pg.wait_for_timeout(500);P.append(pg)
    J="""n=>{const c=document.querySelector('canvas'),gl=c.getContext('webgl2')||c.getContext('webgl'),q=new Uint8Array(4);game.S.mode='play';game.K.KeyW=(window.B_=(window.B_||0)+1)%4>1?1:0;const a=performance.now();for(let i=0;i<n;i++){game.step(.033);game.draw(.033);gl.readPixels(0,0,1,1,6408,5121,q)}return(performance.now()-a)/n}"""
    for p in P:p.evaluate(J,20)
    A,B=[],[]
    for k in range(int(sys.argv[3]) if len(sys.argv)>3 else 60):
        o=[0,1] if k%2 else [1,0];r={}
        for i in o:r[i]=P[i].evaluate(J,6)
        A.append(r[0]);B.append(r[1])
    d=[x-y for x,y in zip(A,B)];d.sort();t=d[len(d)//6:-(len(d)//6)]
    print(sys.argv[1],round(st.median(A),1),sys.argv[2],round(st.median(B),1),'difference',round(st.mean(t),2),'+-',round(st.stdev(t)/len(t)**.5,2),'ms');b.close()
''')
