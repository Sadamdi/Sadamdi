# Header SVG v2: typing animation. usage: python gen_header.py dark|light > out.svg
import sys
from xml.sax.saxutils import escape as E
dark=sys.argv[1]=='dark'
if dark: BG,PANEL,LINE,TX,MU,AC,KEY,STR,NUM='#0d1117','#161b22','#30363d','#e6edf3','#8b949e','#00ADD8','#79c0ff','#a5d6ff','#ffa657'
else:    BG,PANEL,LINE,TX,MU,AC,KEY,STR,NUM='#f7f5ef','#ffffff','#d8d4c8','#1c1b19','#6b6860','#007d9c','#0550ae','#0a3069','#b35900'
MONO="ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"
SANS="'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"
CW=8.6  # mono char width at 15px (generous)
defs=[];css=[];body=[]
n=[0]
def typed(x,y,parts,start,cps=22,size=15):
    """parts: list of (text,color). Types left-to-right starting at `start` seconds."""
    n[0]+=1;i=n[0]
    text=''.join(t for t,_ in parts);L=len(text);dur=L/cps
    w=L*CW*size/15+14
    defs.append(f'<clipPath id="c{i}"><rect class="t{i}" x="{x-2}" y="{y-size-4}" width="{w:.0f}" height="{size+10}"/></clipPath>')
    css.append(f'.t{i}{{animation:ty{i} {dur:.2f}s steps({L}) {start:.2f}s both}}@keyframes ty{i}{{from{{width:0}}to{{width:{w:.0f}px}}}}')
    spans=''.join(f'<tspan fill="{c}">{E(t)}</tspan>' for t,c in parts)
    body.append(f'<text xml:space="preserve" clip-path="url(#c{i})" x="{x}" y="{y}" font-family="{MONO}" font-size="{size}">{spans}</text>')
    # caret riding along while typing
    if 0: css.append(f'.k{i}{{animation:kv{i} {dur:.2f}s steps({L}) {start:.2f}s both, hide .01s {start+dur+.35:.2f}s forwards}}@keyframes kv{i}{{from{{transform:translateX(0)}}to{{transform:translateX({L*CW*size/15:.0f}px)}}}}')
    if 0: body.append(f'<rect class="k{i} pre" x="{x}" y="{y-size+2}" width="8" height="{size+1}" fill="{AC}" opacity=".85"/>')
    return start+dur
t=0.3
body.append(f'<rect width="1200" height="320" rx="14" fill="{BG}"/>')
body.append(f'<rect class="bar" x="56" y="44" width="1088" height="2" fill="{AC}"/>')
body.append(f'<g class="in" style="animation-delay:.1s"><rect x="56" y="66" width="46" height="24" rx="4" fill="{AC}"/><text x="79" y="83" font-family="{MONO}" font-size="13" font-weight="700" fill="{BG}" text-anchor="middle">GET</text></g>')
t=typed(114,83,[('/engineers/',MU),('sadamdi',TX)],t)
t+=.35
body.append(f'<g class="in" style="animation-delay:{t:.2f}s"><text x="56" y="150" font-family="{SANS}" font-size="50" font-weight="700" fill="{TX}" letter-spacing="-1">Sulthan Adam Rahmadi</text></g>')
body.append(f'<text class="in" style="animation-delay:{t+.2:.2f}s" x="56" y="190" font-family="{SANS}" font-size="21" fill="{TX}">Backend Engineer <tspan fill="{MU}">· Go · TypeScript · Node.js</tspan></text>')
body.append(f'<text class="in" style="animation-delay:{t+.35:.2f}s" x="56" y="222" font-family="{SANS}" font-size="16" fill="{MU}">Lead GDGOC UIN Malang · Google Student Ambassador 2025</text>')
# rotating "currently" ticker (loops forever)
body.append(f'<g class="in" style="animation-delay:{t+.5:.2f}s"><circle class="dot" cx="62" cy="270" r="5" fill="{AC}"/><text x="76" y="275" font-family="{MONO}" font-size="14" fill="{MU}">currently:</text></g>')
ticks=['building Soko (5 Go services)','shipping Kelilink realtime APIs','leading GDGOC UIN Malang','wiring AI agents with 40 tools']
for k,s in enumerate(ticks):
    body.append(f'<text class="tk" style="animation-delay:{t+.5+k*3:.2f}s" x="170" y="275" font-family="{MONO}" font-size="14" fill="{TX}">{E(s)}</text>')
css.append(f'.tk{{opacity:0;animation:tick 12s linear infinite}}@keyframes tick{{0%{{opacity:0;transform:translateY(8px)}}3%,22%{{opacity:1;transform:none}}25%,100%{{opacity:0;transform:translateY(-8px)}}}}')
# response panel: a small terminal window with the JSON body typing out
px,py,pw,ph=680,58,464,236
body.append(f'<g class="in" style="animation-delay:{t+.2:.2f}s"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
            f'<path d="M{px} {py+12}a12 12 0 0 1 12-12h{pw-24}a12 12 0 0 1 12 12v24h-{pw}z" fill="{BG}" opacity=".55"/>'
            f'<line x1="{px}" y1="{py+36}" x2="{px+pw}" y2="{py+36}" stroke="{LINE}"/>'
            + ''.join(f'<circle cx="{px+20+k*16}" cy="{py+18}" r="5" fill="{c}"/>' for k,c in enumerate(['#ff5f57','#febc2e','#28c840']))
            + f'<text x="{px+pw/2}" y="{py+23}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MU}">response.json</text>'
            f'<rect x="{px+pw-78}" y="{py+9}" width="64" height="18" rx="9" fill="{AC}" opacity=".16"/><text x="{px+pw-46}" y="{py+22}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{AC}">200 OK</text></g>')
r=t+.6
lines=[[('{',TX)],
       [('  "role"',KEY),(': ',TX),('"backend engineer"',STR),(',',TX)],
       [('  "stack"',KEY),(': [',TX),('"Go"',STR),(', ',TX),('"TypeScript"',STR),(', ',TX),('"Node.js"',STR),('],',TX)],
       [('  "endpoints_shipped"',KEY),(': ',TX),('638',NUM),(',',TX)],
       [('  "ai_agent_tools"',KEY),(': ',TX),('40',NUM),(',',TX)],
       [('  "side_quest"',KEY),(': ',TX),('"anime & game"',STR),(',',TX)],
       [('  "based_in"',KEY),(': ',TX),('"Malang, ID"',STR)],
       [('}',TX)]]
for j,ln in enumerate(lines):
    yy=py+62+j*21
    body.append(f'<text class="in" style="animation-delay:{r:.2f}s" x="{px+16}" y="{yy}" font-family="{MONO}" font-size="11" fill="{LINE}" text-anchor="end">{j+1}</text>'.replace(f'x="{px+16}"',f'x="{px+26}"'))
    r=typed(px+38,yy,ln,r+.04,cps=48,size=13.5)
body.append(f'<rect class="cur" x="{px+48}" y="{py+62+7*21-12}" width="8" height="14" fill="{AC}" style="animation-delay:{r:.2f}s"/>')
css.append(f'.cur{{opacity:0;animation:blink 1.1s steps(1) infinite}}@keyframes blink{{0%{{opacity:1}}50%{{opacity:0}}}}')
base=f'''.in{{animation:fade .5s ease-out both}}@keyframes fade{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
@keyframes hide{{to{{opacity:0}}}}
.dot{{animation:pulse 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.3}}}}
.bar{{animation:grow 1.4s cubic-bezier(.2,.8,.2,1) .1s both;transform-box:fill-box;transform-origin:left}}@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.pre{{opacity:0}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.tk{{opacity:0}}.tk:first-of-type{{opacity:1}}}}'''
# static fallback: carets hidden, ticker shows first phrase only when CSS absent? (no CSS => all ticks overlap) -> keep first tick visible by default
print(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-label="Sulthan Adam Rahmadi, Backend Engineer. Go, TypeScript, Node.js. Lead GDGOC UIN Malang, Google Student Ambassador 2025.">
<defs>{"".join(defs)}</defs><style>{base}{"".join(css)}</style>{"".join(body)}</svg>''')
