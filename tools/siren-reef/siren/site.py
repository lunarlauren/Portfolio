s=open('/home/claude/siren/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js','/sirenreef/three.min.js?v=149')
r('<title>Siren reef</title>','<title>Siren reef | Laur3n</title>\n<meta name="description" content="A browser game by Laur3n. Swim as Yunoire from the web series Seafoam, enchant pirate crews with your song and lead their ships onto the rocks.">\n<link rel="canonical" href="https://laur3n.net/sirenreef/">')
open('/home/claude/portfolio/public/sirenreef/index.html','w').write(s)
