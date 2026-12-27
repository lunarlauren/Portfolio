# how she moves, in curves: hands, head, lids, gaze, mouth over 24 s treading water, then singing, then swimming with a turn (move.py index.html [old.html])
import sys,json
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P=sys.argv[1:] or ['index.html'];K=['hand left up/down','hand right up/down','head yaw','head pitch','head roll','lids','gaze','mouth','chest yaw']
fig,ax=plt.subplots(len(K),len(P),figsize=(13*len(P),16),squeeze=False)
for k,f in enumerate(P):
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',f).replace("m.type=='error' and","0 and")
    src+='''
    pg.set_default_timeout(300000);pg.set_viewport_size({'width':80,'height':120})
    pg.evaluate("()=>{for(const C of[WebGL2RenderingContext])for(const k of['drawElements','drawArrays'])C.prototype[k]=()=>{}}")
    D=pg.evaluate("""()=>{const o=[],V=game.mer.position.clone(),q=game.mer.quaternion.clone(),E=game.mer.rotation.clone();game.S.mode='play';game.rocks.length=0;Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}
     for(let i=0;i<2400;i++){const t=i/60;game.K.Space=t>16&&t<24?1:0;game.K.KeyW=t>24?1:0;game.K.KeyD=t>30&&t<33?1:0;game.S.voice=1;game.step(1/60);game.draw(1/60);const h=game.head(),b=game.bones;
      const g=n=>{game.arms[n].hand.getWorldPosition(V);return V.y-game.mer.position.y};h.getWorldQuaternion(q);const m=game.mer.getWorldQuaternion(game.mer.quaternion.clone()).invert();E.setFromQuaternion(m.multiply(q),'YXZ');
      o.push([g(0),g(1),E.y,E.x,E.z,game.faceU.blink.value,game.faceU.gaze.value.x,game.faceU.sing.value,b[6].rotation.y])}return o}""");b.close()
'''
    exec(src)
    for j,n in enumerate(K):
        y=[r[j] for r in D];ax[j][k].plot([i/60 for i in range(len(y))],y,lw=.8);ax[j][k].set_ylabel(n);print(f,n,'range %.3f..%.3f  biggest step %.4f'%(min(y),max(y),max(abs(a-b) for a,b in zip(y,y[1:]))))
plt.tight_layout();plt.savefig('m.png',dpi=55)
