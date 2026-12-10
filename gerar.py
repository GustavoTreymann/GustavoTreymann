# Gera os SVGs do perfil. Rodar: python gerar.py
import random
BG='#0d1117'; DOT='#21262d'; OR='#d97757'; INK='#e6edf3'; MUT='#7d8590'; GR='#3fb950'
MONO="ui-monospace,'JetBrains Mono','Cascadia Code',Consolas,monospace"
BODY=['..OOOOOOOOOO..','..OOOOOOOOOO..','..OOOOOOOOOO..','..OOOOOOOOOO..','OOOOOOOOOOOOOO','OOOOOOOOOOOOOO','..OOOOOOOOOO..']
LEGS=['..L.L....L.L..','...L.L..L.L...']

def clawd(x,y,s,id_):
    o=[f'<g id="{id_}" transform="translate({x} {y})" shape-rendering="crispEdges">']
    o.append('<g class="bob">')
    for r,row in enumerate(BODY):
        for c,ch in enumerate(row):
            if ch=='O': o.append(f'<rect x="{c*s}" y="{r*s}" width="{s+0.6}" height="{s+0.6}" fill="{OR}"/>')
    # olhos (piscam)
    o.append('<g class="eyes">')
    for c in (4,9):
        o.append(f'<rect x="{c*s}" y="{1*s}" width="{s}" height="{2*s}" fill="#161616"/>')
    o.append('</g></g>')
    for k,leg in enumerate(LEGS):
        o.append(f'<g class="leg{k}">')
        for c,ch in enumerate(leg):
            if ch=='L': o.append(f'<rect x="{c*s}" y="{7*s}" width="{s}" height="{s*1.4}" fill="{OR}"/>')
        o.append('</g>')
    o.append('</g>'); return '\n'.join(o)

def dots(W,H,step=22,seed=7,glow=26):
    random.seed(seed)
    o=[f'<pattern id="d" width="{step}" height="{step}" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="{DOT}"/></pattern>',
       f'<rect width="{W}" height="{H}" fill="url(#d)"/>']
    for i in range(glow):
        cx=2+step*random.randrange(W//step); cy=2+step*random.randrange(H//step)
        c=random.choice([OR,OR,GR,'#58a6ff']); d=round(random.uniform(2,5),1); b=round(random.uniform(0,4),1)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="2.2" fill="{c}"><animate attributeName="opacity" values="0;1;0" dur="{d}s" begin="{b}s" repeatCount="indefinite"/></circle>')
    return o

STYLE=f'''<style>
.bob{{animation:bob 1.2s steps(2) infinite}}
@keyframes bob{{50%{{transform:translateY(-6px)}}}}
.eyes{{animation:blink 4s infinite}}
@keyframes blink{{0%,92%,100%{{opacity:1}}95%{{opacity:0}}}}
.leg1{{animation:step .6s steps(1) infinite}}
.leg0{{animation:step .6s steps(1) infinite reverse}}
@keyframes step{{0%{{opacity:1}}50%{{opacity:0}}}}
.cur{{animation:cur 1s steps(1) infinite}}
@keyframes cur{{50%{{opacity:0}}}}
.walk{{animation:walk 9s ease-in-out infinite alternate}}
@keyframes walk{{from{{transform:translateX(0)}}to{{transform:translateX(-120px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
text{{font-family:{MONO}}}
</style>'''

def header():
    W,H=1200,360
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Gustavo Treymann, Analista de BI Jr.: dados, automação e IA">',STYLE,'<defs>']
    d=dots(W,H); o.append(d[0]); o.append(f'<clipPath id="r"><rect width="{W}" height="{H}" rx="14"/></clipPath>'); o.append('</defs>')
    o.append(f'<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="{BG}"/>'); o+=d[1:]
    # barra de janela
    o.append(f'<rect width="{W}" height="40" fill="#161b22"/>')
    for i,c in enumerate(['#ff5f56','#ffbd2e','#27c93f']): o.append(f'<circle cx="{24+i*22}" cy="20" r="6.5" fill="{c}"/>')
    o.append(f'<text x="{W/2}" y="25" fill="{MUT}" font-size="14" text-anchor="middle">gustavo@marilia: ~/portfolio — zsh</text>')
    o.append(f'<text x="48" y="96" fill="{GR}" font-size="20">➜ <tspan fill="#58a6ff">~</tspan> <tspan fill="{INK}">whoami</tspan></text>')
    o.append(f'<text x="48" y="160" fill="{INK}" font-size="54" font-weight="700">Gustavo Treymann</text>')
    linhas=[('Analista de BI Jr.',INK),(' · dados · automação · IA',OR)]
    o.append(f'<text x="48" y="204" font-size="24"><tspan fill="{INK}">Analista de BI Jr.</tspan><tspan fill="{OR}"> · dados · automação · IA</tspan></text>')
    # linha digitada
    cmd='cat skills.txt'
    full='SQL · PySpark · Power BI · n8n · Python · agentes de IA'
    cw=12.04 # largura aprox. por caractere a 20px
    o.append(f'<text x="48" y="256" fill="{GR}" font-size="20">➜ <tspan fill="#58a6ff">~</tspan> <tspan fill="{INK}">{cmd}</tspan></text>')
    n=len(full); wfin=n*cw+4
    o.append(f'<clipPath id="t"><rect x="48" y="272" height="34" width="0"><animate attributeName="width" values="0;{wfin};{wfin};0" keyTimes="0;.45;.9;1" dur="8s" calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>')
    # discrete precisa de passos: usa várias keyTimes
    steps=';'.join(str(round(i*cw,1)) for i in range(n+1))
    kt=';'.join(str(round(i/n*.45,4)) for i in range(n+1))
    o[-1]=f'<clipPath id="t"><rect x="48" y="272" height="34" width="0"><animate attributeName="width" values="{steps};{steps.split(";")[-1]};0" keyTimes="{kt};.92;1" dur="9s" calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>'
    o.append(f'<text x="48" y="296" fill="{OR}" font-size="20" clip-path="url(#t)">{full}</text>')
    o.append(f'<rect class="cur" x="{48+n*cw+6}" y="278" width="11" height="22" fill="{INK}"/>')
    o.append(f'<text x="48" y="338" fill="{MUT}" font-size="15">// Marília/SP · cursando Ciência de Dados na UNIVESP · +100 automações no ar</text>')
    # clawd andando
    o.append(f'<g class="walk">{clawd(1000,170,12,"c")}</g>')
    o.append(f'<text x="1016" y="152" fill="{MUT}" font-size="14" class="cur">clawd.exe</text>')
    o.append('</g></svg>'); return '\n'.join(o)

def divider():
    W,H=1200,36
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">',STYLE]
    random.seed(3)
    for i in range(0,W,18):
        c=OR if i%(18*9)==0 else '#30363d'
        b=round(i/W*3,2)
        o.append(f'<circle cx="{i+9}" cy="18" r="3" fill="{c}"><animate attributeName="r" values="2;4;2" dur="3s" begin="{b}s" repeatCount="indefinite"/></circle>')
    o.append('</svg>'); return '\n'.join(o)

def footer():
    W,H=1200,170
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Clawd andando no rodapé">',STYLE,'<defs>']
    d=dots(W,H,glow=14,seed=11); o.append(d[0]); o.append(f'<clipPath id="r"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="{BG}"/>'); o+=d[1:]
    o.append(f'<text x="48" y="78" fill="{GR}" font-size="20">➜ <tspan fill="#58a6ff">~</tspan> <tspan fill="{INK}">echo "obrigado pela visita"</tspan></text>')
    o.append(f'<text x="48" y="114" fill="{INK}" font-size="20">obrigado pela visita<tspan class="cur" fill="{OR}"> █</tspan></text>')
    o.append(f'<g class="walk">{clawd(1010,50,9,"f")}</g>')
    o.append('</g></svg>'); return '\n'.join(o)

for nome,f in [('header.svg',header),('dots.svg',divider),('footer.svg',footer)]:
    open('assets/'+nome,'w',encoding='utf-8').write(f())
print('ok')
