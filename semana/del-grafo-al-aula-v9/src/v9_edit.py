# v9: sin lámina de asesores; título del grafo; ramas de la evaluación en la orquestación
import re,sys
P=sys.argv[1]
h=open(P,encoding='utf-8').read()
def rep(a,b,n=1):
    global h; assert h.count(a)==n,(a[:90],h.count(a)); h=h.replace(a,b)
# 1. borrar lámina de asesores y renumerar
i=h.index('<section class="sl" id="S08" data-title="Equipo de asesores"'); j=h.index('</section>',i)+len('</section>')
h=h[:i]+h[j:].lstrip('\n')
rep('<section class="sl" id="S09" data-title="El tutor de IA"','<section class="sl" id="S08" data-title="El tutor de IA"')
rep("['S09'].forEach","['S08'].forEach")
rep('<section class="sl navy" id="S10" data-title="Cierre"','<section class="sl navy" id="S09" data-title="Cierre"')
rep('cnt-n">1</b> / 10<','cnt-n">1</b> / 9<')
# 2. título de la primera lámina del grafo
rep('data-title="Cómo se conecta el grafo" aria-roledescription="lámina" aria-label="Cómo se conecta el grafo"',
    'data-title="El motor: un grafo de conocimiento" aria-roledescription="lámina" aria-label="El motor: un grafo de conocimiento"')
rep('role="heading" aria-level="1">Cómo se conecta el <b>grafo</b></div>','role="heading" aria-level="1">El motor: <b>Un grafo de conocimiento.</b></div>')
# 3. orquestación: ramas de la evaluación
old_svg=h[h.index('<svg class="a oq-svg"'):h.index('</svg>',h.index('<svg class="a oq-svg"'))+6]
new_svg=('<svg class="a oq-svg" style="left:0;top:0;--d:3" width="1920" height="1080" viewBox="0 0 1920 1080" fill="none" aria-hidden="true">\n'
 '<path class="oq-c nt" d="M1602 508 V542"/>\n'
 '<path class="oq-c gr" d="M1602 542 V576"/><path class="oq-h gr" d="M1596 569 L1602 576 L1608 569"/>\n'
 '<path class="oq-c am" d="M1602 542 H969 V576"/><path class="oq-h am" d="M963 569 L969 576 L975 569"/>\n'
 '<path class="oq-c rd" d="M969 542 H420 V576"/><path class="oq-h rd" d="M414 569 L420 576 L426 569"/>\n'
 '<circle class="oq-bd" cx="1602" cy="542" r="7"/>\n'
 '<path class="oq-c gr" d="M1510 816 V840 H1137"/><path class="oq-c gr" d="M481 840 H108 V405 H116"/><path class="oq-h gr" d="M110 399 L116 405 L110 411"/>\n'
 '</svg>')
rep(old_svg,new_svg)
RET='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/></svg>'
ARR='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
a=h.index('<div class="a cd oq-o oq-st" data-k="f2"'); b=h.index('<div class="a oq-tok"',a)
new_out=('<div class="a cd oq-o oq-st" data-k="f2" style="left:120px;top:576px;width:600px;height:240px;--c:#FB2C36"><span class="oq-t rd">FALLA DOS VECES</span>'
 f'<div class="oq-hh"><span class="h3">Habilidad prerrequisito</span><span class="oq-go rd">{ARR}Se deriva</span></div>'
 '<div class="sm">La IA lee sus respuestas y propone qué reforzar: una habilidad previa del grafo. Al dominarla, sigue su ruta.</div>'
 '<div class="oq-ai" hidden><span class="xs b7">Lectura de la IA</span> <span class="sm ik">“Compara las décimas antes que las unidades”</span> <span class="oq-ok">→ Refuerza: valor posicional con décimas</span></div></div>\n'
 '<div class="a cd oq-o oq-st" data-k="f1" style="left:744px;top:576px;width:450px;height:240px;--c:#FE9A00"><span class="oq-t am">FALLA UNA VEZ · BAJO <span class="par">80 %</span></span>'
 f'<div class="oq-hh"><span class="h3">Se vuelve a enseñar</span><span class="oq-go am">{RET}Vuelve a E1</span></div><div class="sm">Sin penalización: una nueva lección y práctica, y luego la evaluación otra vez.</div></div>\n'
 '<div class="a cd oq-o oq-st" data-k="ok" style="left:1218px;top:576px;width:582px;height:240px;--c:#00BC7D"><span class="oq-t gr">PASA · <span class="par">80 %</span> O MÁS</span>'
 '<div class="oq-hh"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="6" fill="#009966"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="h3">Avanza a la siguiente habilidad</span></div>\n'
 '<div class="oq-rv"><i></i><span class="par">+1</span><i></i><span class="par">+3</span><i></i><span class="par">+7</span></div><div class="sm">Con repetición espaciada: vuelve en repasos a los <span class="par">+1</span>, <span class="par">+3</span> y <span class="par">+7</span> días escolares.</div></div>\n'
 '</div>\n')
h=h[:a]+new_out+h[b:]
# 4. quitar "se revisa"
rep('<div><span class="ch ox-rev">En revisión</span><span class="sm ik b6">La IA propone qué reforzar; se revisa</span></div>',
    '<div><span class="ch ox-rev">En curso</span><span class="sm ik b6">La IA propone qué prerrequisito reforzar</span></div>')
# JS de la animación
rep("f1: [969, 576], f2: [420, 576], ok: [1509, 576]","f1: [969, 576], f2: [420, 576], ok: [1602, 576]")
rep("const STEPS = ['Aprende y practica el mismo día', 'Al día siguiente: 5 de 10, se vuelve a enseñar', 'Falla dos veces: la IA propone y se revisa', 'Pasa: repasos espaciados y otra unidad'];",
    "const STEPS = ['Aprende y practica el mismo día', 'Falla una vez (5 de 10): se vuelve a enseñar', 'Falla dos veces: se deriva a un prerrequisito', 'Pasa: avanza, con repetición espaciada'];")
rep("const SK1 = 'Comparar números con décimas', SK2 = 'Cubos por capa y número de capas';",
    "const SK1 = 'Comparar números con décimas', SK2 = 'Cubos por capa y número de capas', SKP = 'Valor posicional con décimas · prerrequisito';")
rep("    T(() => { go('e1'); score(null); ai.hidden = true; ok.classList.remove('on'); }, t); t = attempt(t + 500, '9 de 10', true);",
    "    T(() => { sk.style.opacity = 0; }, t - 500); T(() => { sk.textContent = SKP; sk.style.opacity = 1; go('e1'); score(null); ai.hidden = true; ok.classList.remove('on'); }, t); t = attempt(t + 500, '9 de 10', true);")
rep("t += 500 + 6 * 260 + 500;","t += 500 + rv.length * 260 + 500;")
CSS='''
/* orquestación · ramas (v9) */
.oq-svg .nt{stroke:#98A2B3}.oq-svg .oq-bd{fill:#fff;stroke:#98A2B3;stroke-width:2.5}
.oq-go{display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 10px;border-radius:1000px;font-size:14px;font-weight:700;white-space:nowrap}
.oq-go.rd{background:rgba(251,44,54,.1);color:#C10007}.oq-go.am{background:rgba(254,154,0,.14);color:#BB4D00}
'''
rep('\n</style>\n</head>',CSS+'\n</style>\n</head>')
open(P,'w',encoding='utf-8').write(h)
print(re.findall(r'<section class="sl[^"]*" id="([^"]+)" data-title="([^"]+)"',h))
low=h.lower(); print({w:low.count(w) for w in ['nimbo','grok','gerardo','kuri','revisa','revisión','asesor','groshell','skinner','guifarro']})
# limpieza posterior: CSS de asesores sin uso y meta versión (aplicado aparte)
