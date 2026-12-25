# the long hair at the moments she changes pose: setting off, slowing down, starting a dive and coming up, from behind (top) and the side. Prints how sharply it bends (degrees between bones; over about 60 it folds)
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    pg.set_default_timeout(120000)
    pg.add_style_tag(content='#start,#hud,#vig,#tags,#mark,#ban{display:none!important}')
    pg.set_viewport_size({'width':330,'height':330})
    from PIL import Image
    o=Image.new('RGB',(3300,2640))
    N="for(let i=0;i<%d;i++){game.step(.0333);game.draw(.0333)}"
    B="""n=>{let m=0,at='';const V=game.mer.position.clone(),W=V.clone();for(let i=0;i<n;i++){game.step(.0333);game.draw(.0333);if(!game.guides)continue;for(const G of game.guides)for(let k=1;k<12;k++){V.subVectors(G.p[k],G.p[k-1]);W.subVectors(G.p[k+1],G.p[k]);const a=V.angleTo(W)*57.3;if(a>m){m=a;at=k}}}return m.toFixed(0)+'@'+at}"""
    pg.evaluate("()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(const s of game.ships){s.x=-90;s.z=90}"+N%90+"}")
    def row(k,name,keys):
        pg.evaluate("k=>{Object.assign(game.K,{KeyW:0,ShiftLeft:0,Space:0,KeyD:0},k)}",keys);q=[]
        for c in range(10):
            q.append(pg.evaluate(B,3))
            for r,(a,d,y,ty) in enumerate([(3.14,3.0,1.7,.8),(1.571,3.6,1.0,.6)]):
                pg.evaluate("([a,d,y,ty])=>{const h=game.head().matrixWorld.elements,p={x:h[12],y:game.mer.position.y,z:h[14]},b=game.mer.rotation.y+a;game.look3(p.x+Math.sin(b)*d,p.y+y,p.z+Math.cos(b)*d,p.x,p.y+ty,p.z)}",[a,d,y,ty]);pg.screenshot(path='v.png');o.paste(Image.open('v.png'),(c*330,(k*2+r)*330))
        print(name,' '.join(q))
    row(0,'set off',{'KeyW':1});pg.evaluate("()=>{"+N%60+"}")
    row(1,'slow down',{});pg.evaluate("()=>{"+N%90+"}")
    row(2,'dive',{'ShiftLeft':1,'KeyW':1});pg.evaluate("()=>{"+N%40+"}")
    row(3,'come up',{})
    o.save('m.png');b.close()
'''
exec(src)
