# does the long hair hold together? Swims on for 30 seconds in open water and then steers, dives and sings, and prints how far neighbouring lengths part (limit .16) ; m.png shows the worst moments, from behind above and from the side
import sys
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':500,'height':460}").replace('siren/index.html','siren/'+(sys.argv+['index.html'])[1])
OPEN=len(sys.argv)<3
src+='''
    pg.set_default_timeout(600000)
    from PIL import Image
    o=Image.new('RGB',(3000,1840));n=0
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.evaluate("""(OPEN)=>{const g=game.guides;window.SP=()=>{let w=0,b=0;for(let i=3;i<g[0].p.length;i++)for(let k=1;k<g.length;k++)w=Math.max(w,g[k].p[i].distanceTo(g[k-1].p[i]));return w};window.WS=[];
      game.S.mode='play';if(OPEN){game.rocks.forEach(r=>{r.x=r.z=900;r.g.visible=false});for(const s of game.ships){s.x=-900;s.z=900}}Object.assign(game.me,{x:0,z:-40});
      window.J=k=>{for(let i=0;i<k;i++){if(OPEN){game.me.x*=.98;if(Math.abs(game.me.z)>70)game.me.z*=.999}game.step(.033);game.draw(.033);WS.push(SP())}}}""",OPEN)
    def seg(tag,keys,k):
        global n
        pg.evaluate("K=>{for(const k of['KeyW','KeyD','KeyA','Space','ShiftLeft'])game.K[k]=0;for(const k of K)game.K[k]=1}",keys);W=[]
        for i in range(0,k,3):
            w=pg.evaluate("()=>{WS.length=0;J(3);return Math.max(...WS)}");W.append(w)
            if w>=max(W[int(len(W)*0):]) and i>k*.3 or not i:
                pg.evaluate("()=>{const p=game.guides[5].p[6],b=game.mer.rotation.y;game.look3(p.x-Math.sin(b)*2.2,p.y+2.6,p.z-Math.cos(b)*2.2,p.x,p.y,p.z)}");pg.screenshot(path='v.png');A=Image.open('v.png').copy()
                pg.evaluate("()=>{const p=game.guides[5].p[6],b=game.mer.rotation.y+1.57;game.look3(p.x+Math.sin(b)*3.4,p.y+.5,p.z+Math.cos(b)*3.4,p.x,p.y,p.z)}");pg.screenshot(path='v.png');B=Image.open('v.png').copy();
                C=(A,B)
        S=sorted(W);print('%-8s worst %.2f  90%% %.2f  median %.2f  share of time over .3: %.0f%%'%(tag,S[-1],S[int(len(S)*.9)],S[len(S)//2],100*sum(x>.3 for x in W)/len(W)))
        for q in C: o.paste(q,(n%6*500,n//6*460));n+=1
    seg('idle',[],90);seg('swim',['KeyW'],600);seg('left',['KeyW','KeyA'],90);seg('right',['KeyW','KeyD'],90);seg('dive',['KeyW','ShiftLeft'],90);seg('up',['KeyW'],60);seg('stop',[],60);seg('sing',['Space'],60)
    o.crop((0,0,3000,(n+5)//6*460)).save('m.png');b.close()
'''
exec(src)
