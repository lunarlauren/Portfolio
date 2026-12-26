# every point of the long hair through 2,400 frames of hard steering at 60, 30, 15 and 7 frames a second: how many are broken (must be 0) and how far the farthest is from her
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("pg.goto(","pg.route('**/index.html',lambda r:r.fulfill(body=open('index.html').read().replace('hairG.attributes.position.needsUpdate=true;','window.HP=hp;hairG.attributes.position.needsUpdate=true;'),content_type='text/html'));pg.goto(")
src+='''
    print(pg.evaluate("""()=>{let bad=0,mx=0,seen=0;const g=game;g.S.mode='play';const chk=()=>{const p=g.mer.position;seen++;for(let i=0;i<HP.length;i+=3){const d=Math.hypot(HP[i]-p.x,HP[i+1]-p.y,HP[i+2]-p.z);if(!(d<1e9))bad++;else if(d>mx)mx=d}};
     for(let i=0;i<2400;i++){const q=i%400;g.K.KeyW=q>80&&q<300?1:0;g.K.KeyD=q%90<30?1:0;g.K.ShiftLeft=q>200&&q<260?1:0;g.K.Space=q>330?1:0;const dt=[.0167,.0333,.066,.14][i/600|0];g.step(dt);g.draw(dt);chk()}return {seen,bad,farthest:mx}}"""))
    b.close()
'''
exec(src)
