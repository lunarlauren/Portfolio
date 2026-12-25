# how straight the long hair hangs over 12 seconds of treading water: average bend per joint, in degrees, of the worst length. About 3 to 6 is smooth, over 15 is a visible zigzag
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}}")
    print('ZIG',pg.evaluate("""()=>{const o=[],V=game.mer.position.clone(),W=V.clone();for(let f=0;f<20;f++){for(let i=0;i<18;i++){game.step(.0333);game.draw(.0333)}let s=0;for(const G of game.guides){let m=0;for(let k=4;k<13;k++){V.subVectors(G.p[k],G.p[k-1]);W.subVectors(G.p[k+1],G.p[k]);m+=V.angleTo(W)*57.3/9}s=Math.max(s,m)}o.push(s.toFixed(0))}return o.join(' ')}"""))
    b.close()
'''
exec(src)
