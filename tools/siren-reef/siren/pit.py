# bodice, flank and armpit up close through one swim stroke: her left side, from below in front, her right side. Usage: pit.py [page.html]
import sys
src=open('neck.py').read().split("    for n,(a,e) in")[0].replace('1.20','.86').replace('index.html',sys.argv[1] if len(sys.argv)>1 else 'index.html')
src=src.replace("(3000,1200)","(3600,1800)").replace("(n%5*600,n//5*600)","(n%6*600,n//6*600)")
T=open('t.py').read()
src=src.replace("open('t.py').read()","open('t.py').read().replace('index.html','%s')"%(sys.argv[1] if len(sys.argv)>1 else 'index.html'))
src+='''    pg.evaluate("()=>{game.K.KeyW=1;"+N%60+"}")
    for n in range(6):
        pg.evaluate("()=>{"+N%7+"}")
        cam(n,1.45,-.05,1.45);cam(n+6,.55,-.35,1.45);cam(n+12,-1.35,-.05,1.45)
    o.save('m.png')
\'\'\'
exec(src)
'''
exec(src)
