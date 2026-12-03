# Animated tech stack card for the profile README (same idea as the old one: tabs crossfade,
# icons float), now with every stack from the portfolio. Logos are embedded as data URIs so
# GitHub's image proxy renders them.  usage: python gen_techstack.py > ../techstack.svg
import base64, urllib.request, sys
D='https://cdn.jsdelivr.net/gh/devicons/devicon/icons/'
S='https://cdn.simpleicons.org/'
CATS=[
 ('Languages','#00ADD8',[('Go','go/go-original-wordmark.svg'),('TypeScript','typescript/typescript-original.svg'),('JavaScript','javascript/javascript-original.svg'),
   ('Python','python/python-original.svg'),('Dart','dart/dart-original.svg'),('Java','java/java-original.svg'),('PHP','php/php-original.svg'),
   ('C#','csharp/csharp-original.svg'),('C++','cplusplus/cplusplus-original.svg'),('HTML','html5/html5-original.svg'),('CSS','css3/css3-original.svg')]),
 ('Backend & APIs','#3fb950',[('Node.js','nodejs/nodejs-original.svg'),('Express','express/express-original.svg'),('Fiber','fiber/fiber-original.svg'),
   ('NestJS','nestjs/nestjs-original.svg'),('FastAPI','fastapi/fastapi-original.svg'),('Prisma','prisma/prisma-original.svg'),('Socket.IO','socketio/socketio-original.svg'),
   ('Swagger','swagger/swagger-original.svg'),('JWT',S+'jsonwebtokens/ffffff'),('Zod',S+'zod'),('Vitest','vitest/vitest-original.svg'),('Jest','jest/jest-plain.svg')]),
 ('Databases & storage','#f0883e',[('PostgreSQL','postgresql/postgresql-original.svg'),('MongoDB','mongodb/mongodb-original.svg'),('Redis','redis/redis-original.svg'),
   ('MySQL','mysql/mysql-original.svg'),('SQLite','sqlite/sqlite-original.svg'),('MinIO',S+'minio/ffffff'),('Supabase','supabase/supabase-original.svg'),('Firebase','firebase/firebase-original.svg')]),
 ('Frontend & mobile','#58a6ff',[('React','react/react-original.svg'),('Flutter','flutter/flutter-original.svg'),('Vite','vitejs/vitejs-original.svg'),
   ('Tailwind','tailwindcss/tailwindcss-original.svg'),('three.js','threejs/threejs-original.svg')]),
 ('AI','#d2a8ff',[('Gemini',S+'googlegemini'),('OpenAI','https://cdn.jsdelivr.net/npm/simple-icons@v11/icons/openai.svg'),('MCP',S+'modelcontextprotocol/ffffff'),('PyTorch','pytorch/pytorch-original.svg')]),
 ('DevOps & cloud','#ff7b72',[('Docker','docker/docker-original.svg'),('Nginx','nginx/nginx-original.svg'),('Linux','linux/linux-original.svg'),
   ('GitHub Actions','githubactions/githubactions-original.svg'),('Cloudflare','cloudflare/cloudflare-original.svg'),('Vercel',S+'vercel/ffffff')]),
 ('Tools','#e3b341',[('Git','git/git-original.svg'),('GitHub',S+'github/ffffff'),('VS Code','vscode/vscode-original.svg'),('Cursor',S+'cursor/ffffff'),
   ('Claude Code',S+'claude'),('Android Studio','androidstudio/androidstudio-original.svg'),('Postman','postman/postman-original.svg'),('Figma','figma/figma-original.svg'),('pnpm','pnpm/pnpm-original.svg')]),
]
def fetch(u):
    u=u if u.startswith('http') else D+u
    if 'openai.svg' in u:  # monochrome black file: recolour for the dark card
        return 'data:image/svg+xml;base64,'+base64.b64encode(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'readme-build'})).read().replace(b'<svg ',b'<svg fill="#ffffff" ')).decode()
    b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'readme-build'}),timeout=30).read()
    return 'data:image/svg+xml;base64,'+base64.b64encode(b).decode()
W,H=900,300; N=len(CATS); SLOT=4; CYC=N*SLOT
pct=lambda s:100*s/CYC
fi,ho,fo=pct(.35),pct(SLOT-.35),pct(SLOT)
out=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tech stack: '+__import__('html').escape('; '.join(c[0]+': '+', '.join(n for n,_ in c[2]) for c in CATS))+'">',
 '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#0d1117"/><stop offset="100%" stop-color="#111a2b"/></linearGradient></defs>',
 '<style>',f'@keyframes f{{0%{{opacity:0}}{fi:.2f}%,{ho:.2f}%{{opacity:1}}{fo:.2f}%,100%{{opacity:0}}}}',
 '@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}',
 f'.sl{{opacity:0;animation:f {CYC}s ease-in-out infinite}}.fl{{animation:fl 3s ease-in-out infinite}}',
 '@keyframes bar{from{transform:scaleX(0)}to{transform:scaleX(1)}}',
 f'.pb{{transform-box:fill-box;transform-origin:left;animation:bar {SLOT}s linear infinite}}',
 '@media (prefers-reduced-motion:reduce){.sl,.fl,.pb{animation:none}.s0{opacity:1}}','</style>',
 f'<rect width="{W}" height="{H}" rx="12" fill="url(#bg)"/>']
for k,(name,col,items) in enumerate(CATS):
    d=-(CYC-k*SLOT)%CYC
    out.append(f'<g class="sl s{k}" style="animation-delay:-{d}s">')
    out.append(f'<text x="36" y="40" font-family="\'Fira Code\',monospace" font-size="15" fill="{col}">{name}</text>')
    out.append(f'<text x="{W-36}" y="40" text-anchor="end" font-family="\'Fira Code\',monospace" font-size="12" fill="#8b949e">{len(items)} item{"s" if len(items)>1 else ""}</text>')
    per=6; rows=[items[i:i+per] for i in range(0,len(items),per)]
    for r,row in enumerate(rows):
        y=108 if len(rows)>1 else 140; y+=r*96; gap=(W-72)/per; x0=36+gap/2+(per-len(row))*gap/2
        for j,(n,u) in enumerate(row):
            x=x0+j*gap
            out.append(f'<g transform="translate({x:.0f},{y})"><g class="fl" style="animation-delay:{(j%6)*.2:.1f}s">'
                       f'<circle r="27" fill="#0d1b26" stroke="{col}" stroke-width="1.4"/><image href="{fetch(u)}" x="-15" y="-15" width="30" height="30"/></g>'
                       f'<text y="50" text-anchor="middle" font-family="\'Segoe UI\',Helvetica,Arial,sans-serif" font-size="13" fill="#e6edf3">{n}</text></g>')
    out.append('</g>')
# tab strip
tw=(W-72)/N
for k,(name,col,_) in enumerate(CATS):
    x=36+k*tw; d=-(CYC-k*SLOT)%CYC
    out.append(f'<rect x="{x+3:.0f}" y="{H-42}" width="{tw-6:.0f}" height="26" rx="13" fill="#0d1117" stroke="#30363d"/>')
    out.append(f'<g class="sl" style="animation-delay:-{d}s"><rect x="{x+3:.0f}" y="{H-42}" width="{tw-6:.0f}" height="26" rx="13" fill="{col}"/></g>')
    out.append(f'<text x="{x+tw/2:.0f}" y="{H-24}" text-anchor="middle" font-family="\'Segoe UI\',Helvetica,Arial,sans-serif" font-size="11.5" fill="#e6edf3">{name.split(" &")[0]}</text>')
out.append('</svg>')
sys.stdout.write('\n'.join(out))
