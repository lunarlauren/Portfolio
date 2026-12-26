# outline of her shoulders, two builds under each other: python3 shv.py index.html old.html (treading water from seven sides, then singing and three moments of the stroke)
s=open('arms.py').read().split('\nimport sys\n',1)[1]
s=s.replace("S=[(0,.3,2.3),(.5,.3,2.3),(1.1,.25,2.3),(1.6,.2,2.3),(2.5,.35,2.3),(-.6,.3,2.3),(-1.3,.2,2.3),(0,.25,2.3),(.7,.2,2.3),(0,.45,2.6),(.8,.3,2.6),(0,.45,2.6),(.8,.3,2.6),(0,.45,2.6)]",
 "S=[(0,.15,1.45),(.5,.15,1.45),(1.1,.15,1.45),(1.6,.1,1.45),(3.1,.2,1.6),(-.6,.15,1.45),(-1.3,.1,1.45),(0,.15,1.6),(.7,.15,1.6),(.9,.6,2.6),(.9,.5,2.6),(1.7,.3,2.6),(-1.5,.4,2.6),(2.6,.5,2.6)]").replace(':.85);',':1.12);').replace('7000','5600').replace('2400','1920').replace('n%7*1000','n%7*800').replace('n//7*1200','n//7*960').replace("Image.open('v.png')","Image.open('v.png').resize((800,960))")
import sys;exec('import sys\n'+s)
