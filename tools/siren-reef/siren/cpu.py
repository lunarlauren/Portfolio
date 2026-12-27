# where the main thread's time goes, function by function, in play (swimming and treading water in turn), drawing itself left out. cpu.py index.html [old.html]
import sys,collections
for f in sys.argv[1:] or ['index.html']:
    src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('index.html',f).replace("m.type=='error' and","0 and")
    src+='''
    pg.set_default_timeout(300000)
    pg.evaluate("()=>{for(const C of[self.WebGL2RenderingContext,self.WebGLRenderingContext])for(const k of['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','clear'])C.prototype[k]=()=>{}}")
    pg.set_viewport_size({'width':120,'height':240})
    pg.evaluate("()=>{for(let i=0;i<60;i++){game.step(.0166);game.draw(.0166)}}")
    c=pg.context.new_cdp_session(pg);c.send('Profiler.enable');c.send('Profiler.setSamplingInterval',{'interval':100});c.send('Profiler.start')
    ms=pg.evaluate("()=>{const a=performance.now();for(let i=0;i<400;i++){const m=(i/100|0)%2;game.K.KeyW=m;game.step(.0166);game.draw(.0166)}game.K.KeyW=0;return (performance.now()-a)/400}")
    p=c.send('Profiler.stop')['profile'];N={n['id']:n for n in p['nodes']};S=collections.Counter()
    for s,d in zip(p['samples'],p['timeDeltas']):
        q=N[s]['callFrame'];S[(q['functionName'] or 'anon')+' '+('three' if 'three' in q['url'] else str(q['lineNumber']+1))]+=d/1000/400
    print(FF,'ms a frame',round(ms,2));[print('  %.3f %s'%(v,k)) for k,v in S.most_common(26)]
    print(pg.evaluate('game.info()'));b.close()
'''.replace('FF',repr(f))
    exec(src)
