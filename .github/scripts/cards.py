"""Build self-hosted profile cards (stats, languages, activity) as animated SVGs.
Runs in GitHub Actions with GITHUB_TOKEN; writes dark + light variants to ./output."""
import json,os,urllib.request,datetime
from xml.sax.saxutils import escape as E
USER=os.environ.get('GH_USER','Sadamdi'); TOKEN=os.environ['GITHUB_TOKEN']; OUT=os.environ.get('OUT_DIR','output')
def gql(q,v):
    r=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q,'variables':v}).encode(),
        {'Authorization':f'bearer {TOKEN}','Content-Type':'application/json','User-Agent':'profile-cards'})
    d=json.load(urllib.request.urlopen(r,timeout=60))
    if 'errors' in d: raise SystemExit(d['errors'])
    return d['data']
Q='''query($login:String!,$after:String){user(login:$login){
 followers{totalCount}
 contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions restrictedContributionsCount
  contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
 repositories(first:100,after:$after,ownerAffiliations:OWNER,isFork:false){totalCount pageInfo{hasNextPage endCursor}
  nodes{stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}}}'''
after=None;repos=[];u=None
while True:
    u=gql(Q,{'login':USER,'after':after})['user']; repos+=u['repositories']['nodes']
    if not u['repositories']['pageInfo']['hasNextPage']: break
    after=u['repositories']['pageInfo']['endCursor']
cc=u['contributionsCollection']; cal=cc['contributionCalendar']
days=[d for w in cal['weeks'] for d in w['contributionDays']]
langs={}
for r in repos:
    for e in r['languages']['edges']:
        n=e['node']['name']; langs.setdefault(n,[0,e['node']['color'] or '#888']); langs[n][0]+=e['size']
top=sorted(langs.items(),key=lambda x:-x[1][0])[:8]; tot=sum(v[0] for _,v in top) or 1
stats=[('Contributions (1y)',cal['totalContributions']),('Commits',cc['totalCommitContributions']),('Pull requests',cc['totalPullRequestContributions']),
       ('Private contributions',cc['restrictedContributionsCount']),('Repositories',u['repositories']['totalCount']),('Stars earned',sum(r['stargazerCount'] for r in repos)),
       ('Followers',u['followers']['totalCount'])]
THEMES={'dark':dict(bg='#0d1117',panel='#161b22',line='#30363d',tx='#e6edf3',mu='#8b949e',ac='#2dd4bf',soft='#0f2f2b'),
        'light':dict(bg='#f7f5ef',panel='#ffffff',line='#d8d4c8',tx='#1c1b19',mu='#6b6860',ac='#0f766e',soft='#e3f1ee')}
SANS="'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"; MONO="ui-monospace,SFMono-Regular,Consolas,monospace"
BASE='''.in{animation:fade .6s ease-out both}@keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.gx{transform-box:fill-box;transform-origin:left;animation:gx 1.1s cubic-bezier(.2,.8,.2,1) both}@keyframes gx{from{transform:scaleX(0)}}
.gy{transform-box:fill-box;transform-origin:bottom;animation:gy .9s cubic-bezier(.2,.8,.2,1) both}@keyframes gy{from{transform:scaleY(0)}}
.ln{stroke-dasharray:40000;animation:dash 2.6s ease-out both}@keyframes dash{from{stroke-dashoffset:40000}to{stroke-dashoffset:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}'''
def svg(w,h,body,label): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{E(label)}"><style>{BASE}</style>{body}</svg>'
def head(c,w,title,sub): return (f'<rect width="{w}" height="100%" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>'
    f'<text x="24" y="38" font-family="{MONO}" font-size="12" fill="{c["ac"]}" font-weight="700">{E(sub)}</text>'
    f'<text x="24" y="62" font-family="{SANS}" font-size="19" font-weight="700" fill="{c["tx"]}">{E(title)}</text>')
os.makedirs(OUT,exist_ok=True)
for th,c in THEMES.items():
    # stats card
    w,h=495,250; b=head(c,w,'GitHub stats',f'GET /users/{USER}/stats')
    for i,(k,v) in enumerate(stats):
        col,row=i%2,i//2; x=24+col*235; y=104+row*38
        b+=f'<g class="in" style="animation-delay:{.15+i*.08:.2f}s"><text x="{x}" y="{y}" font-family="{SANS}" font-size="14" fill="{c["mu"]}">{E(k)}</text><text x="{x+205}" y="{y}" font-family="{MONO}" font-size="15" font-weight="700" fill="{c["tx"]}" text-anchor="end">{v:,}</text></g>'
    open(f'{OUT}/stats-{th}.svg','w',encoding='utf-8').write(svg(w,h,b,f'{USER} GitHub stats'))
    # languages card
    w,h=495,250; b=head(c,w,'Most used languages','by bytes across owned repos')
    x=24; bw=w-48
    for i,(n,(s,col_)) in enumerate(top):
        ww=bw*s/tot; b+=f'<rect class="gx" style="animation-delay:{.1+i*.07:.2f}s" x="{x:.1f}" y="82" width="{max(ww,1.5):.1f}" height="10" fill="{col_}"/>'; x+=ww
    for i,(n,(s,col_)) in enumerate(top):
        cx=24+(i%2)*235; cy=124+(i//2)*30
        b+=f'<g class="in" style="animation-delay:{.4+i*.06:.2f}s"><circle cx="{cx+5}" cy="{cy-4}" r="5" fill="{col_}"/><text x="{cx+18}" y="{cy}" font-family="{SANS}" font-size="14" fill="{c["tx"]}">{E(n)}</text><text x="{cx+205}" y="{cy}" font-family="{MONO}" font-size="13" fill="{c["mu"]}" text-anchor="end">{100*s/tot:.1f}%</text></g>'
    open(f'{OUT}/langs-{th}.svg','w',encoding='utf-8').write(svg(w,h,b,f'{USER} top languages'))
    # activity graph: last 60 days
    d=days[-60:]; w,h=1000,300; b=head(c,w,'Contribution activity',f'last 60 days · {sum(x["contributionCount"] for x in d)} contributions')
    px,py,pw,ph=48,96,w-80,160; mx=max(1,max(x['contributionCount'] for x in d))
    for k in range(5):
        yy=py+ph-ph*k/4; b+=f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="{c["line"]}" stroke-dasharray="2 4"/><text x="{px-10}" y="{yy+4:.1f}" font-family="{MONO}" font-size="11" fill="{c["mu"]}" text-anchor="end">{round(mx*k/4)}</text>'
    step=pw/(len(d)-1); pts=[(px+i*step,py+ph-ph*x['contributionCount']/mx) for i,x in enumerate(d)]
    bw_=max(2,step*.55)
    for i,(x_,y_) in enumerate(pts):
        b+=f'<rect class="gy" style="animation-delay:{i*.012:.2f}s" x="{x_-bw_/2:.1f}" y="{y_:.1f}" width="{bw_:.1f}" height="{py+ph-y_:.1f}" rx="1.5" fill="{c["soft"]}"/>'
    line=' '.join(f'{x_:.1f},{y_:.1f}' for x_,y_ in pts)
    b+=f'<polyline class="ln" points="{line}" fill="none" stroke="{c["ac"]}" stroke-width="2.2" stroke-linejoin="round"/>'
    for i in range(0,len(d),10):
        b+=f'<text x="{pts[i][0]:.1f}" y="{py+ph+22}" font-family="{MONO}" font-size="11" fill="{c["mu"]}" text-anchor="middle">{datetime.date.fromisoformat(d[i]["date"]).strftime("%d %b")}</text>'
    open(f'{OUT}/activity-{th}.svg','w',encoding='utf-8').write(svg(w,h,b,f'{USER} contribution activity'))
print('cards written to',OUT)
