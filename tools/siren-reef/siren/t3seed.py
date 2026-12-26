# is a lost level in t3.py luck or the build? Plays levels 1, 3 and 5 with the same random numbers in each build given: python3 t3seed.py index.html old.html
import sys
t=open('t3.py').read();play=t[t.index('print(pg.evaluate("""')+len('print(pg.evaluate("""'):];play=play[:play.index('"""')].replace('[1,3,5,8]','[1,3,5]')
for f in sys.argv[1:]:
    exec(open('t.py').read().split("    pg.evaluate('game.step(.5)")[0].replace('siren/index.html','siren/'+f).replace("m.type=='error' and","False and")+'''
    pg.set_default_timeout(600000);pg.click('#go')
    for s in range(1,7):
        pg.evaluate("s=>{let q=s*7919;Math.random=()=>(q=q*16807%2147483647)/2147483647}",s);print(f,'seed',s,pg.evaluate(play),flush=True)
    b.close()
''')
