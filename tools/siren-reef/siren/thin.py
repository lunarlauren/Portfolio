# how wide the lower half of the long hair looks measured across the hair itself (wide.py measures level, which flatters hair that hangs at a slant): 40 moments, 16 angles. Per angle: mean, narrowest tenth, share that is a cord (under .10). python3 thin.py index.html old.html
import sys
for f in (sys.argv[1:] or ['index.html','old.html']):
    f,*E=f.split('@')
    H=open(f).read().replace('hairG.attributes.position.needsUpdate=true;','window.HS=[hsP,hsR,HG];hairG.attributes.position.needsUpdate=true;')
    for e in E:
        a,b=e.split('=>');assert H.count(a)==1,(a,H.count(a));H=H.replace(a,b)
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("pg.goto(","pg.route('**/index.html',lambda r:r.fulfill(body=H,content_type='text/html'));pg.goto(")
    src+='''
    R=pg.evaluate("""()=>{const g=game,A=Array.from({length:16},()=>[]);Math.random=()=>.5;g.S.mode='play';Object.assign(g.me,{x:60,z:-60});for(const s of g.ships){s.x=-90;s.z=90}for(let i=0;i<70;i++){g.step(.0333);g.draw(.0333)}
     for(let n=0;n<40;n++){for(let i=0;i<16;i++){g.step(.0333);if(i>12)g.draw(.0333)}const[P,R,G]=HS,b=g.mer.rotation.y;
      for(let a=0;a<16;a++){const t=b+a*Math.PI/8,c=Math.cos(t),s=Math.sin(t),X=(i,q)=>P[(i*G+q)*3]*c-P[(i*G+q)*3+2]*s,Y=(i,q)=>P[(i*G+q)*3+1];
       for(let i=14;i<R-2;i++){let ux=X(i+1,5)-X(i-1,5),uy=Y(i+1,5)-Y(i-1,5);const m=Math.hypot(ux,uy);ux/=m;uy/=m;let l=9e9,h=-9e9;for(let q=0;q<G;q++){const w=X(i,q)*uy-Y(i,q)*ux;l=Math.min(l,w);h=Math.max(h,w)}A[a].push(h-l)}}}
     return A.concat([A.flat()]).map(x=>{x.sort((p,q)=>p-q);return[x.reduce((p,q)=>p+q)/x.length,x[x.length*.1|0],x.filter(q=>q<.10).length/x.length]})}""")
    print(f,E);[print('  '+n+'  '+'  '.join('%.2f'%r[k] for r in R)) for k,n in enumerate(['mean','10% ','cord'])]
    b.close()
'''
    exec(src)
