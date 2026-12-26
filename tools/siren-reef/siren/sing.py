# the bodice while she sings, seen from seven angles in a row: the shade must stay one strip that narrows and widens
src=open('neck.py').read().split("    for n,(a,e) in")[0].replace('1.20','.84')
src+='''    pg.evaluate("()=>{game.K.Space=1;"+N%50+"}")
    for n in range(10): cam(n,-.9+n*.2,.12,1.1)
    o.save('m.png')
\'\'\'
exec(src)
'''
exec(src)
