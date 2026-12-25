base=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace("pg.add_init_script('window.__stop=1')","pg.set_default_timeout(120000)").replace("{'width':390,'height':780}","{'width':1280,'height':720}")
import sys
src=base.replace('siren/index.html','siren/'+sys.argv[1])+'''
    pg.evaluate("()=>{game.S.mode='play';window.F=0;const c=()=>{F++;requestAnimationFrame(c)};c()}");pg.wait_for_timeout(9000)
    print(sys.argv[1],pg.evaluate("async()=>{const a=game.S.t,b=performance.now(),f=F;await new Promise(r=>setTimeout(r,8000));const w=(performance.now()-b)/1000;return 'game seconds per real second '+((game.S.t-a)/w).toFixed(2)+', fps '+((F-f)/w).toFixed(1)}"))
    b.close()
'''
exec(src)
