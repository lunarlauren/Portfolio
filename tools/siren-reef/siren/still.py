# what drawing alone costs, on a still picture, builds in turn in one browser (steadier than duel.py for a change in a shader): python3 still.py new.html old.html [more.html]. In play from behind, then her upper body filling the screen, then as far off as on the menu; ms a picture, middle value of 60, and the difference to the last build with its error
import sys,statistics as st
base=open('t.py').read().split("    pg.on('pageerror'")[0]
exec(base+'''
    P=[];F=sys.argv[1:]
    for f in F:
        pg=b.new_page(viewport={'width':800,'height':700});pg.set_default_timeout(120000);pg.on('pageerror',lambda e:print('ERR',e));pg.add_init_script('window.__stop=1')
        pg.add_init_script('{let a=1;Math.random=()=>{a=(a*16807)%2147483647;return a/2147483647}}')
        pg.route('**/*',lambda r: r.fulfill(path='x/package/build/three.min.js',content_type='text/javascript') if 'three' in r.request.url else (r.continue_() if r.request.url.startswith('file') else r.abort()))
        pg.goto('file:///home/claude/siren/'+f);pg.wait_for_timeout(500);P.append(pg)
        pg.evaluate("()=>{game.S.mode='play';for(let i=0;i<40;i++){game.step(.033);game.draw(.033)}}")
    J="""([v,n])=>{const c=document.querySelector('canvas'),gl=c.getContext('webgl2')||c.getContext('webgl'),q=new Uint8Array(4),p=game.mer.position,g=game.mer.rotation.y+.3,a=performance.now();for(let i=0;i<n;i++){v==2?game.look3(p.x+Math.sin(g)*3.6,p.y+1.9,p.z+Math.cos(g)*3.6,p.x,p.y+1.35,p.z):v?game.look3(p.x+Math.sin(g)*1.6,p.y+1.2,p.z+Math.cos(g)*1.6,p.x,p.y+1.1,p.z):game.look3(p.x-Math.sin(g)*6,p.y+3,p.z-Math.cos(g)*6,p.x,p.y+.6,p.z);gl.readPixels(0,0,1,1,6408,5121,q)}return(performance.now()-a)/n}"""
    for v in(0,1,2):
        R=[[] for _ in F]
        for k in range(60):
            for i in [(k+j)%len(F) for j in range(len(F))][::1 if k%2 else -1]:R[i].append(P[i].evaluate(J,[v,4]))
        for i,f in enumerate(F):
            d=sorted(x-y for x,y in zip(R[i],R[-1]))[10:50];print(['play','close','menu'][v],f,round(st.median(R[i]),2),'difference',round(st.mean(d),2),'+-',round(st.stdev(d)/40**.5,2))
    b.close()
''')
