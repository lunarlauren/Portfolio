import sys
base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("{'width':390,'height':780}","{'width':1280,'height':720}")
def run(page):
    src=base.replace('siren/index.html','siren/'+page)+'''
    pg.set_default_timeout(200000)
    r=pg.evaluate("""()=>{game.S.mode='play';game.K.KeyW=1;for(let i=0;i<30;i++){game.step(.0333);game.draw(.0333)}const g=game,gl=document.getElementById('c').getContext('webgl2'),px=new Uint8Array(4);let sc=g.mer;while(sc.parent)sc=sc.parent;const c=g.cam.position.clone(),m=g.mer.position;const rend=()=>{g.look3(c.x,c.y,c.z,m.x,m.y,m.z);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)};
     const T=()=>{rend();const v=[];for(let i=0;i<7;i++){const a=performance.now();rend();v.push(performance.now()-a)}return Math.round(v.sort((a,b)=>a-b)[3])};
     const sea=sc.children.find(o=>o.material&&o.material.uniforms&&o.material.uniforms.rk),sky=sc.children.find(o=>o.material&&o.material.uniforms&&!o.material.uniforms.rk),o={};o.all=T();sea.visible=false;o.noSea=T();sea.visible=true;sky.visible=false;o.noSky=T();sky.visible=true;g.mer.visible=false;o.noMer=T();g.mer.visible=true;const L=sc.children.find(q=>q.castShadow&&q.isLight);L.castShadow=false;o.noShadow=T();for(const q of sc.children)q.visible=false;o.empty=T();return JSON.stringify(o)}""");print(r);b.close()
'''
    exec(src,{'P':None})
run(sys.argv[1])
