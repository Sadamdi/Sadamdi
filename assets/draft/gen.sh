#!/bin/sh
# gen.sh <dark|light> > file.svg
if [ "$1" = dark ]; then BG=#0d1117; PANEL=#161b22; LINE=#30363d; TXT=#e6edf3; MUTED=#8b949e; ACC=#2dd4bf; KEY=#79c0ff; STR=#a5d6ff; NUM=#ffa657;
else BG=#f7f5ef; PANEL=#ffffff; LINE=#d8d4c8; TXT=#1c1b19; MUTED=#6b6860; ACC=#0f766e; KEY=#0550ae; STR=#0a3069; NUM=#b35900; fi
MONO="ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"
SANS="'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"
cat <<SVG
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-label="Sulthan Adam Rahmadi, Backend Engineer. Go, TypeScript, Node.js. Lead GDGOC UIN Malang.">
<style>
.m{font-family:$MONO}.s{font-family:$SANS}
.in{animation:fade .5s ease-out both}
@keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.cur{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}
.dot{animation:pulse 2.4s ease-in-out infinite;transform-origin:center;transform-box:fill-box}@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}
.bar{animation:grow 1.6s cubic-bezier(.2,.8,.2,1) .2s both;transform-origin:left;transform-box:fill-box}@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){.in,.bar{animation:none;opacity:1;transform:none}.cur,.dot{animation:none}}
</style>
<rect width="1200" height="320" rx="14" fill="$BG"/>
<rect class="bar" x="56" y="44" width="1088" height="2" fill="$ACC"/>
<g class="m in" style="animation-delay:.1s">
 <rect x="56" y="66" width="46" height="24" rx="4" fill="$ACC"/>
 <text x="79" y="83" font-size="13" font-weight="700" fill="$BG" text-anchor="middle">GET</text>
 <text x="114" y="83" font-size="15" fill="$MUTED">/engineers/<tspan fill="$TXT">sadamdi</tspan></text>
</g>
<text class="s in" style="animation-delay:.35s" x="56" y="150" font-size="50" font-weight="700" fill="$TXT" letter-spacing="-1">Sulthan Adam Rahmadi</text>
<text class="s in" style="animation-delay:.55s" x="56" y="190" font-size="21" fill="$TXT">Backend Engineer <tspan fill="$MUTED">· Go · TypeScript · Node.js</tspan></text>
<text class="s in" style="animation-delay:.7s" x="56" y="222" font-size="16" fill="$MUTED">Lead GDGOC UIN Malang · Google Student Ambassador 2025</text>
<g class="m in" style="animation-delay:.85s" font-size="14" fill="$MUTED">
 <circle class="dot" cx="62" cy="270" r="5" fill="$ACC"/>
 <text x="76" y="275">building Soko &amp; Kelilink in production</text>
</g>
<g transform="translate(704 66)">
 <rect width="440" height="214" rx="10" fill="$PANEL" stroke="$LINE"/>
 <g class="m" font-size="14">
  <text class="in" style="animation-delay:.9s" x="20" y="30" fill="$ACC" font-weight="700">200 OK <tspan fill="$MUTED" font-weight="400">· application/json</tspan></text>
  <line x1="0" y1="44" x2="440" y2="44" stroke="$LINE"/>
  <text class="in" style="animation-delay:1.1s" x="20" y="70" fill="$TXT">{</text>
  <text class="in" style="animation-delay:1.25s" x="36" y="92"><tspan fill="$KEY">"role"</tspan><tspan fill="$TXT">: </tspan><tspan fill="$STR">"backend"</tspan><tspan fill="$TXT">,</tspan></text>
  <text class="in" style="animation-delay:1.4s" x="36" y="114"><tspan fill="$KEY">"endpoints_shipped"</tspan><tspan fill="$TXT">: </tspan><tspan fill="$NUM">638</tspan><tspan fill="$TXT">,</tspan></text>
  <text class="in" style="animation-delay:1.55s" x="36" y="136"><tspan fill="$KEY">"ai_agent_tools"</tspan><tspan fill="$TXT">: </tspan><tspan fill="$NUM">40</tspan><tspan fill="$TXT">,</tspan></text>
  <text class="in" style="animation-delay:1.7s" x="36" y="158"><tspan fill="$KEY">"based_in"</tspan><tspan fill="$TXT">: </tspan><tspan fill="$STR">"Malang, ID"</tspan></text>
  <text class="in" style="animation-delay:1.85s" x="20" y="180" fill="$TXT">}<tspan class="cur" fill="$ACC">▍</tspan></text>
 </g>
</g>
</svg>
SVG
