#!/usr/bin/env python3
"""Arma la guía "los 3 ajustes de corte + hacks de CapCut" (lo que se manda a quien comenta CORTE en el reel 03).

Reusa el diseño de la guía de restaurantes (colores, Inter Tight + Caveat, tubos, burbujas).
Uso: python3 construir.py && node pdf.js salida.pdf
"""
import os, importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('base', os.path.join(AQUI, '..', 'plan-restaurantes', 'construir.py'))
base = importlib.util.module_from_spec(spec); spec.loader.exec_module(base)
MAG, LIMA, CHAR, DEEP, TINT, PAPER = base.MAG, base.LIMA, base.CHAR, base.DEEP, base.TINT, base.PAPER
tubo, burbujas = base.tubo, base.burbujas


def pie(n, tema='claro'):
    return f"<div class='pie {tema}'><span>the formulab</span><span>3 ajustes de corte en CapCut</span><span>{n:02d}</span></div>"


def pasos(lista, tema):
    return ''.join(f"<li><span class='pn'>{i}</span><p>{x}</p></li>" for i, x in enumerate(lista, 1))


AJUSTES = [
    dict(nombre='corta en movimiento', mano='nunca en silencio',
         idea='Cambia de plano justo cuando algo se mueve (giras la cabeza, levantas la mano, entra un objeto) o cuando terminas una frase. El movimiento esconde el corte: el ojo lo sigue y no se da cuenta del salto.',
         mal='Cortar en una pausa, con la cara quieta y la boca cerrada. Se ve el "brinco" y se siente amateur.',
         pasos=['Toca el clip y activa la <b>forma de onda</b> del audio para ver dónde hablas y dónde hay silencio.',
                'Haz zoom a la línea de tiempo con dos dedos para ver cada palabra.',
                'Pon el cabezal en el último cuadro de la frase o en el primer cuadro de un gesto y toca <b>Dividir</b>.',
                'Selecciona el pedazo de silencio que sobra y <b>Elimínalo</b>. Los clips se juntan solos.',
                'Repite en cada pausa larga y revisa que no se coma el final de ninguna palabra.'],
         tip='Deja 2 o 3 cuadros de aire después de la última sílaba. Si cortas pegado, la palabra suena mordida.'),
    dict(nombre='el hook va rápido', mano='los primeros 3 segundos',
         idea='En el hook, haz de 3 a 4 cortes de menos de un segundo cada uno. El ritmo rápido al inicio le dice al cerebro "aquí pasa algo" y evita que deslicen. Después del hook, baja el ritmo para que se entienda.',
         mal='Un plano fijo de 5 segundos al inicio, o un ritmo rápido en todo el video que cansa y no deja leer.',
         pasos=['Graba el hook en 3 o 4 tomas distintas: cerca, lejos, de lado, con un objeto.',
                'Ponlas una tras otra y recorta cada una a menos de un segundo (unos 20–25 cuadros a 30 fps).',
                'Corta siempre en una palabra, no a la mitad de la idea: la frase completa tiene que entenderse.',
                'Si solo tienes una toma, divídela y haz un <b>zoom</b> distinto en cada pedazo (100 %, 115 %, 100 %).',
                'Después del segundo 3, deja cada plano al menos 2 segundos.'],
         tip='Mira el hook en silencio: si se entiende y se siente ágil sin audio, funciona.'),
    dict(nombre='el texto entra con el corte', mano='el que lo hace ver pro',
         idea='Cada vez que cambias de plano, cambia también el texto en pantalla. Cuando texto y corte coinciden, el video se entiende sin audio y se ve hecho a propósito, aunque lo grabes con celular.',
         mal='Un texto que aparece a destiempo, a medio plano, o el mismo texto encima de tres cortes distintos.',
         pasos=['Agrega el texto con <b>Texto › Agregar texto</b> y escribe lo que dices en ese plano (máximo 6 palabras).',
                'Arrastra el inicio del texto hasta que <b>se pegue</b> al inicio del clip (CapCut lo imanta cuando están alineados).',
                'Haz lo mismo con el final: el texto termina donde termina el plano.',
                'Duplica el texto para el siguiente plano y solo cambia las palabras: así mantienes el mismo estilo.',
                'Deja el texto en la zona segura: lejos de la parte de abajo y del lado derecho, donde Instagram pone botones.'],
         tip='Usa una sola animación de entrada para todos los textos (o ninguna). Diez animaciones distintas se ven a plantilla.'),
]

HACKS = [
    ('texto detrás de ti', 'Duplica tu clip en <b>Superposición</b>, en el de arriba usa <b>Eliminar fondo</b> y pon el texto entre los dos. Queda detrás de tu cabeza.'),
    ('subtítulos automáticos', 'Usa <b>Subtítulos automáticos</b> y luego revísalos uno por uno: corrige nombres, números y palabras en inglés. Un error de dedo se ve descuidado.'),
    ('voz limpia', 'En el clip, toca <b>Reducir ruido</b>. Quita el zumbido del aire acondicionado o la calle sin cambiar tu voz.'),
    ('zoom suave', 'Pon dos <b>fotogramas clave</b>: uno al 100 % y otro al 110–115 % un segundo después. Un acercamiento lento en la frase importante enfatiza sin cortar.'),
    ('B-roll encima', 'Agrega tus tomas de apoyo con <b>Superposición</b> en lugar de cortar tu clip. Así tu audio sigue corriendo debajo, sin saltos.'),
    ('congelar para enfatizar', 'Con <b>Congelar</b> detienes medio segundo un cuadro justo en la palabra clave y le pones el texto grande encima.'),
    ('música que no tape', 'Baja la música a un 10–20 % y súbela solo donde no hablas. Mejor aún: agrégala bajita desde Instagram para que cuente como audio en tendencia.'),
    ('color sin filtro', 'En <b>Ajustar</b>, sube apenas el brillo y el contraste y baja un poco la temperatura si se ve amarillo. Los filtros fuertes envejecen el video.'),
    ('velocidad con curva', 'En <b>Velocidad › Curva</b> acelera los traslados (caminar, abrir una caja) y deja normal cuando hablas. Ahorras segundos sin que se note.'),
    ('tu propio estilo', 'Cuando tengas un texto con tu fuente y tus colores, duplícalo siempre en lugar de crear uno nuevo. Tus videos se van a reconocer solos.'),
]

ATAJOS = [('Dividir en el cabezal', 'Ctrl / Cmd + B'), ('Deshacer', 'Ctrl / Cmd + Z'), ('Reproducir / pausa', 'barra espaciadora'), ('Copiar y pegar un texto con su estilo', 'Ctrl / Cmd + C, luego V'), ('Mover un cuadro a la vez', 'flechas ← →')]

P = []
n = 1

# 1 · portada
P.append(f"""
<section class='pg claro portada'>
  <img class='logo' src='img/logo.png'>
  <div class='pill lima'>GUÍA GRATIS · CAPCUT</div>
  <h1 class='h-portada' style='font-size:122px'>3 ajustes<br>de corte</h1>
  <div class='mano' style='color:{MAG};font-size:74px;margin:8px 0 26px'>+ 10 hacks de CapCut</div>
  <p class='sub'>Los tres ajustes que usamos en todos nuestros videos para que la gente no se vaya, paso a paso en CapCut, y los trucos que hacen que un video de celular se vea pro.</p>
  <div class='portada-tubos'>{tubo(MAG, 130, .4, -10, CHAR)}{tubo(LIMA, 130, .7, 0, CHAR)}{tubo(MAG, 130, .9, 12, CHAR)}</div>
  <div class='portada-burbujas'>{burbujas(MAG, LIMA, CHAR)}</div>
  <div class='sello-mini'>grabado con celular,<br>editado en CapCut</div>
</section>"""); n += 1

# 2 · por qué el corte
P.append(f"""
<section class='pg oscuro'>
  <div class='pill lima'>ANTES DE EMPEZAR</div>
  <h2 class='blanco'>la gente no se va por tu idea, <span class='mano' style='color:{MAG}'>se va por el corte</span></h2>
  <p class='lead claro-txt'>Puedes tener la mejor idea del mundo: si los primeros segundos se sienten lentos o el video da brincos raros, la gente desliza. El corte es lo que hace que un video se sienta ágil, claro y hecho a propósito.</p>
  <div class='card-osc' style='margin-bottom:22px'>
    <h3>lo que mide Instagram</h3>
    <p class='p-osc'>Adam Mosseri, director de Instagram, ha dicho que una de las señales que más pesan para recomendar un reel es el <b>tiempo de visualización</b>. Cada corte bien hecho es un segundo más que se quedan.</p>
  </div>
  <h3 class='lima-t'>los 3 ajustes</h3>
  <div class='capas'>
    <div><span class='fn'>01</span><b>corta en movimiento</b><p>Nunca en silencio.</p></div>
    <div><span class='fn'>02</span><b>el hook va rápido</b><p>3 o 4 cortes en los primeros 3 segundos.</p></div>
    <div><span class='fn'>03</span><b>el texto entra con el corte</b><p>Cada plano trae su texto.</p></div>
  </div>
  {pie(n, 'oscuro')}
</section>"""); n += 1

# 3–5 · ajustes
for i, a in enumerate(AJUSTES, 1):
    tema = 'claro' if i % 2 else 'oscuro'
    P.append(f"""
<section class='pg {tema} hookpg'>
  <div class='hk-top'><div class='pill lima'>AJUSTE N.º {i:02d}</div><span class='hk-num'>{i:02d}</span></div>
  <h1 class='h-hook'>{a['nombre']}</h1>
  <div class='mano' style='color:{MAG};font-size:58px;margin:2px 0 16px'>{a['mano']}</div>
  <p class='porque {tema}'><b>La idea.</b> {a['idea']}</p>
  <div class='mini {tema} cuid' style='margin-bottom:18px'><h4>lo que se ve mal</h4><p>{a['mal']}</p></div>
  <div class='formula' style='font-size:30px;padding:20px 26px 22px'><span class='fl'>en CapCut, paso a paso</span><ol class='pasos2'>{pasos(a['pasos'], tema)}</ol></div>
  <div class='mini {tema}'><h4>tip</h4><p>{a['tip']}</p></div>
  {pie(n, tema)}
</section>"""); n += 1

# 6–7 · hacks
for parte, rango in enumerate([HACKS[:5], HACKS[5:]]):
    tema = 'oscuro' if parte == 0 else 'claro'
    off = parte * 5
    items = ''.join(f"<div class='hack {tema}'><span class='hn'>{off + k:02d}</span><div><b>{t}</b><p>{d}</p></div></div>" for k, (t, d) in enumerate(rango, 1))
    titulo = f"10 hacks de CapCut <span class='mano' style='color:{MAG}'>{'(1 de 2)' if parte == 0 else '(2 de 2)'}</span>"
    P.append(f"""
<section class='pg {tema}'>
  <div class='pill {'lima' if parte == 0 else 'magenta'}'>HACKS</div>
  <h2 class='{'blanco' if tema == 'oscuro' else ''}'>{titulo}</h2>
  <div class='hacks'>{items}</div>
  {pie(n, tema)}
</section>"""); n += 1

# 8 · exportar + atajos
at = ''.join(f"<tr><td>{a}</td><td><b>{k}</b></td></tr>" for a, k in ATAJOS)
P.append(f"""
<section class='pg oscuro'>
  <div class='pill lima'>EXPORTAR Y SUBIR</div>
  <h2 class='blanco'>que no se pierda <span class='mano' style='color:{MAG}'>la calidad</span></h2>
  <div class='card-osc'>
    <ul class='puntos'>
      <li><b>Formato:</b> 9:16 (1080 × 1920). Graba vertical desde el inicio.</li>
      <li><b>Exporta en</b> 1080p y la misma velocidad de cuadros que grabaste (30 fps casi siempre). Exportar en más resolución no se ve mejor en Instagram.</li>
      <li><b>Tasa de bits:</b> si tu versión te deja elegir, usa la recomendada o la más alta.</li>
      <li><b>En Instagram:</b> activa <i>Subir con la máxima calidad</i> en la configuración de uso de datos y calidad multimedia, y sube con wifi.</li>
      <li><b>Portada:</b> elige un cuadro donde se lea el texto del hook, o sube una portada aparte.</li>
    </ul>
  </div>
  <h3 class='lima-t' style='margin-top:26px'>atajos si editas en compu</h3>
  <table class='mes atajos'>{at}</table>
  <p class='nota'>Los nombres de los botones pueden cambiar un poco según tu versión e idioma, y algunas funciones son de CapCut Pro.</p>
  {pie(n, 'oscuro')}
</section>"""); n += 1

# 9 · checklist
checks = ['Ningún corte cae en un silencio.', 'Los primeros 3 segundos tienen 3 o 4 cortes.', 'Después del hook, cada plano dura al menos 2 segundos.', 'Cada texto empieza y termina con su plano.', 'Los textos tienen 6 palabras o menos.', 'Todo el texto está en la zona segura.', 'La voz se oye limpia y la música no la tapa.', 'Revisé los subtítulos automáticos uno por uno.', 'Lo vi completo en silencio y se entiende.']
ck = ''.join(f"<li><span class='box'></span>{x}</li>" for x in checks)
P.append(f"""
<section class='pg claro'>
  <div class='pill magenta'>CHECKLIST</div>
  <h2>antes de exportar, <span class='mano' style='color:{MAG}'>pásalo por aquí</span></h2>
  <div class='check grande'><ul>{ck}</ul></div>
  <h3 style='margin-top:30px'>el orden para editar <span class='mano' style='color:{MAG}'>sin perderte</span></h3>
  <div class='orden'>{''.join(f"<div><span class='fn'>{i:02d}</span><b>{t}</b></div>" for i, t in enumerate(['quita silencios', 'arma el hook', 'pon los textos', 'limpia el audio', 'ajusta el color', 'exporta'], 1))}</div>
  {pie(n)}
</section>"""); n += 1

# cierre
P.append(f"""
<section class='pg magenta-bg cierre'>
  <div class='pill oscuro-pill'>¿LO HACEMOS CONTIGO?</div>
  <h1 class='h-cierre'>el corte es<br>la mitad</h1>
  <div class='mano' style='color:{CHAR};font-size:56px;margin:8px 0 26px;max-width:820px;line-height:1.05'>la otra mitad es saber qué contar<br>y cómo hacer que se antoje</div>
  <div class='pasos-cierre'>
    <div><span class='fn'>01</span><b>diagnóstico</b><p>Revisamos tu cuenta y lo que hace único a tu negocio.</p></div>
    <div><span class='fn'>02</span><b>tu fórmula</b><p>Tus series de contenido con hooks y un calendario a tu medida.</p></div>
    <div><span class='fn'>03</span><b>producción</b><p>Grabamos y editamos contigo, o le enseñamos a tu equipo.</p></div>
  </div>
  <div class='cta'>escríbenos por mensaje directo</div>
  <div class='logo-card'><img src='img/logo.png'><span>contenido orgánico que no se siente planeado.</span></div>
  <div class='cierre-tubo'>{tubo(LIMA, 100, .6, 14, CHAR)}</div>
</section>""")

CSS = base.CSS + f"""
.p-osc{{font-size:24px;line-height:1.38;color:#e9e6ea}} .lima-t{{color:{LIMA};margin-top:6px}}
.capas{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}} .capas>div{{background:#24242b;border-radius:22px;padding:22px 20px}}
.capas .fn{{font-weight:800;color:{LIMA};font-size:22px;letter-spacing:2px}} .capas b{{display:block;font-size:30px;letter-spacing:-.03em;margin:6px 0 8px;line-height:1.02}} .capas p{{font-size:22px;line-height:1.32;color:#cfccd2}}
.hk-top{{display:flex;justify-content:space-between;align-items:flex-start}}
.hk-num{{font-weight:800;font-size:170px;line-height:.8;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:4px {MAG};margin-top:-12px}}
.h-hook{{font-size:88px;letter-spacing:-.055em;margin-top:-30px;max-width:760px;line-height:.95}}
.formula{{background:{LIMA};color:{CHAR};border-radius:26px;font-weight:800;letter-spacing:-.02em;line-height:1.12;margin-bottom:16px}}
.formula .fl{{display:block;font-size:18px;letter-spacing:3px;text-transform:uppercase;margin-bottom:10px;font-weight:700}}
.pasos2{{list-style:none}} .pasos2 li{{display:flex;gap:14px;align-items:flex-start;margin-bottom:9px}}
.pasos2 .pn{{flex:none;width:36px;height:36px;border-radius:18px;background:{CHAR};color:{LIMA};font-size:20px;display:flex;align-items:center;justify-content:center}}
.pasos2 p{{font-size:24px;line-height:1.3;font-weight:700;letter-spacing:-.01em}} .pasos2 b{{color:{DEEP}}}
.porque{{font-size:27px;line-height:1.4;margin-bottom:16px}} .porque.oscuro{{color:#e4e1e6}} .porque b{{color:{MAG}}}
.mini{{border-radius:20px;padding:16px 22px}} .mini.oscuro{{background:#24242b}} .mini.claro{{background:#fff;border:2px solid #ece6ec}}
.mini h4{{font-weight:800;font-size:24px;letter-spacing:-.01em;margin-bottom:6px;color:{LIMA}}} .mini.claro h4{{color:{DEEP}}}
.mini.cuid h4:before{{content:'× ';color:{MAG}}} .mini p{{font-size:24px;line-height:1.34}} .mini.oscuro p{{color:#dcd9de}}
.hacks{{display:grid;gap:14px;margin-top:6px}}
.hack{{display:flex;gap:20px;border-radius:22px;padding:22px 26px;align-items:flex-start}} .hack.oscuro{{background:#24242b}} .hack.claro{{background:#fff;border:2px solid #ece6ec}}
.hn{{flex:none;font-weight:800;font-size:54px;letter-spacing:-.05em;color:{MAG};line-height:.9;width:76px}}
.hack b{{display:block;font-size:34px;letter-spacing:-.03em;margin-bottom:6px}} .hack.oscuro b{{color:#fff}}
.hack p{{font-size:25px;line-height:1.36}} .hack.oscuro p{{color:#dcd9de}} .hack.oscuro p b{{display:inline;font-size:inherit;color:{LIMA};letter-spacing:0}} .hack.claro p b{{display:inline;font-size:inherit;color:{DEEP};letter-spacing:0}}
.atajos td{{font-size:24px;color:#e9e6ea;background:#24242b !important;border-bottom:2px solid {CHAR} !important;padding:14px 20px !important}} .atajos td b{{color:{LIMA}}}
.nota{{font-size:19px;color:#a9a6ad;margin-top:16px;line-height:1.35}}
.orden{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:14px}} .orden>div{{background:{LIMA};border-radius:20px;padding:18px 20px}} .orden .fn{{font-weight:800;color:{DEEP};font-size:20px;letter-spacing:2px}} .orden b{{display:block;font-size:30px;letter-spacing:-.03em;margin-top:4px}}
.check.grande li{{font-size:26px;margin-bottom:18px}} .check.grande ul{{columns:1}}
"""

html = f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>3 ajustes de corte en CapCut · the formulab</title><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
open(os.path.join(AQUI, 'guia.html'), 'w').write(html)
print(len(P), 'páginas')
