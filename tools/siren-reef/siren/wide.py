# how wide the long hair looks from the waist down, in numbers: 60 moments treading water, 24 angles all round, slices .06 high. Per build: mean width, the narrowest tenth, how much of it is a cord (under .10): python3 wide.py index.html old.html
import sys
for f in (sys.argv[1:] or ['index.html','old.html']):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("pg.goto(","pg.route('**/index.html',lambda r:r.fulfill(body=open(FF).read().replace('hairG.attributes.position.needsUpdate=true;','window.HP=hp;hairG.attributes.position.needsUpdate=true;'),content_type='text/html'));pg.goto(").replace('FF',repr(f))
    src+='''
    print(f,pg.evaluate("""()=>{const g=game,W=[],S=[],B=[];Math.random=()=>.5;g.S.mode='play';Object.assign(g.me,{x:60,z:-60});for(const s of g.ships){s.x=-90;s.z=90}for(let i=0;i<90;i++){g.step(.0333);g.draw(.0333)}
     for(let n=0;n<60;n++){for(let i=0;i<15;i++){g.step(.0333);if(i>11)g.draw(.0333)}const p=g.mer.position,b=g.mer.rotation.y;let lo=1e9;for(let i=1;i<HP.length;i+=3)lo=Math.min(lo,HP[i]);
      for(let a=0;a<24;a++){const t=b+a*Math.PI/12,c=Math.cos(t),s=Math.sin(t),L=[],H=[];for(let i=0;i<HP.length;i+=3){const k=Math.floor((HP[i+1]-lo)/.06);if(k<2||k>19)continue;const x=HP[i]*c-HP[i+2]*s;if(!(L[k]<x))L[k]=x;if(!(H[k]>x))H[k]=x}
       for(let k=2;k<20;k++)if(L[k]!==undefined){W.push(H[k]-L[k]);if(a%12==5||a%12==6||a%12==7)S.push(H[k]-L[k]);if(a>=9&&a<=15)B.push(H[k]-L[k])}}}
     const q=A=>{A.sort((x,y)=>x-y);const r=x=>+x.toFixed(3);return{mean:r(A.reduce((x,y)=>x+y,0)/A.length),tenth:r(A[A.length*.1|0]),cord:r(A.filter(x=>x<.10).length/A.length)}};return {all:q(W),sides:q(S),behind:q(B)}}"""))
    b.close()
'''
    exec(src)
