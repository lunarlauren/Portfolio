# chest and shoulders from the sides: ten angles from her right side round to her left
src=open('neck.py').read().split("    for n,(a,e) in")[0].replace('1.20','1.08')
src+='''    for n in range(10): cam(n,[-1.571,-1.35,-1.15,-1.0,-.85,.7,.9,1.1,1.3,1.571][n],.12,.95)
    o.save('m.png')
\'\'\'
exec(src)
'''
exec(src)
