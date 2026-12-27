# what each part of the picture costs: frame time with one part hidden at a time (gpu.py [page.html])
import sys
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',sys.argv[1] if len(sys.argv)>1 else 'index.html').replace("m.type=='error' and","0 and")
src+='''
    pg.set_default_timeout(300000);pg.click('#go')
    for r in pg.evaluate("""()=>{const gl=document.querySelector('canvas').getContext('webgl2'),b=new Uint8Array(4);game.S.mode='play';let sc=game.mer;while(sc.parent)sc=sc.parent;
     const T=()=>{const a=[];for(let i=0;i<24;i++){const q=performance.now();game.step(.0166);game.draw(.0166);gl.readPixels(0,0,1,1,6408,5121,b);a.push(performance.now()-q)}a.sort((x,y)=>x-y);return a[12]};T();const out=[['all',T()]];
     const tri=o=>{let n=0;o.traverseVisible(q=>{if(q.geometry){const g=q.geometry;n+=(g.index?g.index.count:g.attributes.position?g.attributes.position.count:0)/3*(q.isInstancedMesh?q.count:1)}});return n|0};
     sc.children.slice().forEach((o,i)=>{const t=tri(o);if(!o.visible||!(t>300||o===game.sea||o.scale.x>50))return;const vis=o.visible;const d=Object.getOwnPropertyDescriptor(o,'visible');Object.defineProperty(o,'visible',{get:()=>false,set:()=>{},configurable:true});out.push([i+' '+o.type+' '+(o.material?o.material.type:'')+(o===game.sea?' sea':o===game.mer?' mer':'')+' tris '+t,T()]);Object.defineProperty(o,'visible',{value:true,writable:true,configurable:true,enumerable:true})});
     let key;sc.traverse(o=>{if(o.isDirectionalLight&&o.castShadow)key=o});key.castShadow=false;T();out.push(['no shadows',T()]);out.push(['all again without shadows',T()]);return out}"""):print(r[0],round(r[1],1))
    b.close()
'''
exec(src)
