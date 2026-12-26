# chest and shoulders up close, treading water, from ten angles in a row: the shade must stay one clean shape that starts at the neck
src=open('neck.py').read().split("    for n,(a,e) in")[0].replace('1.20','1.05')
src+='''    for n in range(10): cam(n,-.9+n*.2,.15,.95)
    o.save('m.png')
\'\'\'
exec(src)
'''
exec(src)
