set -e
cd /home/claude/hands && python3 upper.py >/tmp/up.txt
python3 - <<'P'
s=open('/home/claude/siren/model.js').read();i=s.index('const FACE={');j=s.index('\n',i);open('/home/claude/siren/model.js','w').write(s[:i]+open('/home/claude/hands/face.js').read().strip()+s[j:])
P
cd /home/claude/siren && python3 mod.py && python3 g.py
