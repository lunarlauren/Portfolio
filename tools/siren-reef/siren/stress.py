# random steering, diving and singing among the real rocks and ships at 60, 30, 15 and 7 frames a second: the furthest neighbouring lengths of hair ever part, and how far any length is drawn out
import sys
for f in (sys.argv[1:] or ['index.html']):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('siren/index.html','siren/'+f)
    exec(src+'''
    pg.set_default_timeout(900000)
    print(f);print(pg.evaluate("""()=>{let q=7;const R=()=>(q=q*16807%2147483647)/2147483647,g=game.guides,L=[];for(const[dt,n]of[[1/60,2400],[1/30,2400],[1/15,1200],[1/7,600]]){let w=0,st=0,c=0;Object.assign(game.me,{x:-2,z:-40});
      for(let i=0;i<n;i++){game.S.mode='play';game.S.hp=3;if(!(i%Math.round(.9/dt))){for(const k of['KeyW','KeyA','KeyD','Space','ShiftLeft'])game.K[k]=0;game.K.KeyW=R()<.85?1:0;const r=R();if(r<.3)game.K.KeyA=1;else if(r<.6)game.K.KeyD=1;const u=R();if(u<.2)game.K.ShiftLeft=1;else if(u<.3)game.K.Space=1}
       for(let k=Math.ceil(dt/.05-1e-6),j=0;j<k;j++)game.step(dt/k);game.draw(Math.min(.066,dt));if(i<20)continue;let m=0;for(let j=3;j<15;j++)for(let k=0;k<11;k++){if(k)m=Math.max(m,g[k].p[j].distanceTo(g[k-1].p[j]));st=Math.max(st,g[k].p[j].distanceTo(g[k].p[j-1])/g[k].seg)}w=Math.max(w,m);if(m>.3)c++}
      L.push(Math.round(1/dt)+' fps: part worst '+w.toFixed(2)+', over .3 '+(100*c/n).toFixed(1)+'% of the time, drawn out '+st.toFixed(2)+' times')}return L.join('\\\\n')}"""));b.close()
''')
