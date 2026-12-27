# Last step: the look of watchseafoam.com. Puts ui.css and the markup of every screen into a finished page.
#   from ui import skin   used by g.py and by site.py
import re
def bar(name,tone=''): return f'<div class="bar {tone}" aria-hidden="true"><i></i><i></i><i></i><b>{name}</b><span>_ □ ×</span></div>'.replace('bar "','bar"')
REEF=dict(title='Siren reef',file='siren_reef.exe',wide='5.02',end='ship_log.txt',extra='',skip='',cont='',
 intro='Hold Sing until a pirate crew is spellbound, then swim behind a rock. They will follow you straight onto it.',
 keys='Left thumb swims, right thumb looks around. On a computer: WASD, drag to look, Space to sing, Shift to dive.')
BOARD=dict(title='The Stowaway',file='the_stowaway.exe',wide='6.75',end='the_stowaway.exe',
 extra='\n/* the prologue: no salvage, no grotto, smaller buttons */\n#top>span:nth-child(2),#top>span:nth-child(3),#left,#end .over{display:none!important}#act{gap:8px}#sing,#dive{width:80px;height:80px;font-size:18px}#ban b{font-size:min(19vw,110px)}#sing::before{inset:7px}\n.skip{display:block;text-align:center;padding:10px 0 0}',
 skip='<a class="skip" href="./?boarded=skip">Skip minigame and continue the story</a>',
 cont='<a id="continueStory" class="go" href="./?boarded=1" hidden style="padding-top:15px">Continue the story</a>',
 intro='Nova is missing. The Sunset might be your only chance of finding her. Swim toward the ship, sing to distract its crew, then dive and approach the hull.',
 keys='Drag anywhere on the sea to swim and steer. Tap Sing or Dive to toggle; you can use one thumb. On a computer: WASD, Space to sing, Shift to dive.')
def skin(s,k=REEF,css='ui.css'):
    i=re.search(r'<link rel="stylesheet" href="https://fonts|<style>',s).start(); j=re.search(r'<script src="[^"]*three',s).start()
    crate='<svg viewBox="0 0 20 20" aria-hidden="true"><path fill="#ffc98a" d="M2 4h16v13H2z"/><path stroke="#7a3f86" stroke-width="2" fill="none" d="M2 4h16v13H2zM2 10h16M6 4v13M14 4v13"/></svg>'
    html=f'''<style>
{open(css).read().strip()}{k['extra']}
</style></head><body>
<canvas id="c" aria-label="Game view: a mermaid at sea"></canvas>
<div id="vig"></div><div id="hurt"></div><div id="tags"></div><div id="mark" class="tag" hidden>Hide behind this rock</div><div id="ban" role="status"><b></b><span></span></div><div id="stick" hidden><i></i></div>
<div id="hud" hidden>
 <div id="top"><span id="lv">Level 1</span><span id="hp" aria-label="Health"></span><span>{crate}<b id="sal">0</b></span>
 <button id="mute" aria-label="Sound on or off"><svg viewBox="0 0 22 22" fill="none" stroke="#bff9ff" stroke-width="2"><path fill="#bff9ff" d="M3 8h4l5-4v14l-5-4H3z"/><path id="wav" d="M15 8q2 3 0 6M18 6q3 5 0 10"/></svg></button></div>
 <div id="tip" role="status"></div>
 <div id="left"><button id="reef" hidden>Raise reef</button><button id="build" hidden>Build grotto</button></div>
 <div id="act"><button id="dive">Dive</button><button id="sing">Sing</button></div>
</div>
<section class="panel" id="start"><h1 class="logo" style="--w:{k['wide']}">{k['title']}</h1><div class="win">{bar(k['file'])}<div class="in"><p id="who">Play as Yunoire from <a href="https://watchseafoam.com">Seafoam</a></p><p id="intro">{k['intro']}</p><button class="go" id="go" disabled>Loading the sea</button><button class="over" hidden>Start over from level 1</button><p id="keys">{k['keys']}</p>{k['skip']}</div></div></section>
<section class="panel" id="shop" hidden><div class="win">{bar('grotto.exe','pink')}<div class="in"><h2>Your grotto</h2><p>You have <b id="s2"></b> salvage. Resting here has healed you.</p><div id="items"></div><button class="go" id="back">Back to the sea</button></div></div></section>
<section class="panel" id="end" hidden><div class="win">{bar(k['end'],'lilac')}<div class="in"><h2 id="eh"></h2><p id="ep"></p><button class="go" id="again">Try again</button>{k['cont']}<button class="over">Start over from level 1</button></div></div></section>

'''
    s=s[:i]+html+s[j:]
    for a,b in (("'#ff6b57':'#2c5f66'","'#ff6ad5':'#33477a'"),):   # hearts
        assert s.count(a)+s.count(b)==1,a; s=s.replace(a,b)
    return s
