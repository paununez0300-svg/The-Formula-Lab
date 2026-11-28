#!/usr/bin/env python3
"""Arma la guía "10 hooks que sí funcionan para tu negocio" (lo que se manda a quien comenta ERRORES).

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
    return f"<div class='pie {tema}'><span>the formulab</span><span>10 hooks que sí funcionan</span><span>{n:02d}</span></div>"


def formula_html(txt):
    # [huecos] en Caveat magenta dentro de la fórmula
    out, dentro = '', False
    for ch in txt:
        if ch == '[': out += "<span class='hueco'>"; dentro = True
        elif ch == ']': out += '</span>'; dentro = False
        else: out += ch
    return out


HOOKS = [
    dict(nombre='el error', mano='deja de hacer esto', formula='deja de [hacer X] si quieres [resultado]',
         porque='Perder nos pesa más que ganar: un error que quizá estás cometiendo detiene el pulgar más rápido que un consejo. Además pone a quien ve en el centro: "¿lo estoy haciendo yo?".',
         ej=[('restaurante', 'Deja de subir fotos de tu menú si quieres que te escriban para reservar.'), ('marca personal', 'Deja de decir "en este video te voy a enseñar" si quieres que te vean completo.'), ('servicio', 'Deja de mandar cotizaciones por PDF si quieres cerrar más ventas.')],
         pantalla='Tú a cámara, señalando o negando con la mano. Texto arriba: "deja de [X]" con [X] tachado.', cuidado='Que el error sea real y común. Si nadie lo comete, nadie se identifica.'),
    dict(nombre='lo que nadie dice', mano='la brecha de curiosidad', formula='lo que nadie te dice de [tema]',
         porque='Abre un hueco entre lo que la persona sabe y lo que quiere saber. El psicólogo George Loewenstein describió la curiosidad como una incomodidad leve que queremos resolver: la única forma de cerrar ese hueco es quedarse.',
         ej=[('restaurante', 'Lo que nadie te dice de abrir un restaurante: el primer año no se vende comida, se vende confianza.'), ('marca personal', 'Lo que nadie te dice de emprender a los 25.'), ('servicio', 'Lo que nadie te dice antes de contratar a un fotógrafo de bodas.')],
         pantalla='Plano cerrado, voz baja, como quien cuenta un secreto. Texto: la frase completa.', cuidado='Cumple la promesa en los primeros segundos después del hook; si el "secreto" es obvio, se siente engaño.'),
    dict(nombre='la lista con remate', mano='y el último es el que casi nadie nota', formula='[número] [cosas] que [resultado], y la [última] es la que casi nadie nota',
         porque='El número le dice al cerebro cuánto va a tardar (y que vale la pena). El remate deja un ciclo abierto hasta el final: subes el tiempo de visualización, una de las señales que más pesan en Reels.',
         ej=[('restaurante', '3 platillos que tienes que pedir aquí, y el tercero casi nadie lo conoce.'), ('marca personal', '3 cosas que hacen que tu contenido se sienta anuncio, y la tercera casi nadie la nota.'), ('servicio', '4 señales de que tu web está espantando clientes, y la última es la peor.')],
         pantalla='Número grande en pantalla que se va llenando (1/3, 2/3, 3/3). Cada punto con su título.', cuidado='Guarda de verdad lo mejor para el final y numera en pantalla: si se pierden, se van.'),
    dict(nombre='el llamado', mano='esto es para ti', formula='si tienes [negocio / situación] y [problema], esto es para ti',
         porque='Escuchar algo que nos describe exactamente nos hace voltear (como cuando oyes tu nombre en una fiesta). Filtra a tu cliente ideal y le dice "te estoy hablando a ti".',
         ej=[('restaurante', 'Si tienes un restaurante y neta no sabes qué subir, esto es para ti.'), ('marca personal', 'Si llevas meses subiendo contenido y nadie te escribe, esto es para ti.'), ('servicio', 'Si das clases y todos te preguntan precio y desaparecen, esto es para ti.')],
         pantalla='Tú mirando directo a la lente. Texto arriba con el "si tienes…" y una etiqueta de a quién va.', cuidado='Entre más específico, mejor: "si tienes una taquería" gana a "si tienes un negocio".'),
    dict(nombre='resultado primero', mano='empieza por el final', formula='así quedó [resultado]… y así lo hicimos',
         porque='Enseñas la recompensa antes del proceso: quien ve ya sabe por qué quedarse. Es el formato de "detrás de cámaras" que más se comparte, y los envíos son otra de las señales que más pesan.',
         ej=[('restaurante', 'Así sale nuestro pan de las 7 am… y esto pasó desde las 4.'), ('marca personal', 'Este reel tuvo más mensajes que todo mi mes… y lo grabé con el celular en 10 minutos.'), ('servicio', 'Así quedó la cocina de Ana… y así estaba hace 3 semanas.')],
         pantalla='La toma más espectacular en el segundo 0, sin intro. Luego corte al inicio del proceso.', cuidado='La primera toma tiene que ser la mejor de todo el video, no una cualquiera.'),
    dict(nombre='la opinión impopular', mano='lo contrario a lo que todos dicen', formula='opinión impopular: [creencia común] no [funciona / es cierta]',
         porque='Rompe el patrón: todos dicen lo mismo y tú no. Genera curiosidad en quien está de acuerdo y conversación en quien no, y los comentarios también cuentan.',
         ej=[('restaurante', 'Opinión impopular: las promociones no llenan tu restaurante.'), ('marca personal', 'Opinión impopular: no necesitas subir todos los días.'), ('servicio', 'Opinión impopular: bajar tus precios no te trae mejores clientes.')],
         pantalla='Tú con cara seria o una pausa antes de hablar. Texto: "opinión impopular:" en una etiqueta.', cuidado='Defiéndela con argumentos. Polémica sin sustento se siente de relleno.'),
    dict(nombre='el POV', mano='la escena que todos vivieron', formula='POV: [situación muy específica que vive tu cliente]',
         porque='Pone a quien ve dentro de una escena que reconoce al instante. Lo identificable se comparte ("este eres tú") y eso es justo lo que el algoritmo premia.',
         ej=[('restaurante', 'POV: llega una mesa de 12 sin reservar un sábado a las 9.'), ('marca personal', 'POV: tu tía te pregunta a qué te dedicas y le dices "creo contenido".'), ('servicio', 'POV: el cliente te pide "algo sencillito" un viernes a las 6 pm.')],
         pantalla='Actúa la escena o grábala real. El texto "POV:" arriba hace todo el trabajo; casi no hace falta voz.', cuidado='Entre más concreta la escena (hora, lugar, frase), más gente se ve reflejada.'),
    dict(nombre='la pregunta que duele', mano='la pregunta que ya se hicieron', formula='¿por qué tu [cosa] no [resultado que esperan]?',
         porque='Una pregunta pide respuesta: el cerebro no la deja ir. Si toca un problema que la persona ya tiene, sentirá que el video habla de ella.',
         ej=[('restaurante', '¿Por qué tu restaurante tiene buenas reseñas y sigue vacío entre semana?'), ('marca personal', '¿Por qué tus reels tienen vistas pero nadie te escribe?'), ('servicio', '¿Por qué te piden cotización y luego te dejan en visto?')],
         pantalla='Pregunta escrita completa arriba desde el primer cuadro. Tú, pensativa, antes de responder.', cuidado='Responde rápido: la pregunta engancha, la respuesta es lo que hace que te guarden.'),
    dict(nombre='el dato concreto', mano='números, horas, lugares', formula='[número exacto] + [algo que no se ve]: [lo que pasa]',
         porque='Lo específico es creíble y fácil de imaginar. "Mucho tiempo" no se ve; "12 horas" sí. Entre más concreto el número o el detalle, más se antoja quedarse.',
         ej=[('restaurante', 'Esta salsa lleva 12 horas y 9 chiles distintos.'), ('marca personal', 'Grabé 30 reels en un día con el celular. Esto aprendí.'), ('servicio', '1 llamada de 15 minutos nos ahorra 3 semanas de cambios.')],
         pantalla='El número gigante en pantalla mientras lo dices. Muestra la prueba (el reloj, la olla, el calendario).', cuidado='Usa números reales de tu negocio. Inventar uno es la forma más rápida de perder confianza.'),
    dict(nombre='en medio de la historia', mano='empieza cuando ya pasó algo', formula='[momento de tensión]. [contexto en una frase].',
         porque='Saltarte la introducción y empezar en el conflicto hace que quien ve necesite saber cómo llegaste ahí. Es la forma más natural de abrir un ciclo sin decir "quédate hasta el final".',
         ej=[('restaurante', 'Casi cerramos en marzo. Esto fue lo que cambiamos.'), ('marca personal', 'Renuncié a mi trabajo con un mes de ahorros. Te cuento cómo me fue.'), ('servicio', 'El cliente canceló el evento un día antes. Y aun así fue nuestro mejor mes.')],
         pantalla='Empieza con la frase más fuerte, sin "hola" ni presentación. Voz con emoción real.', cuidado='La historia tiene que llegar a algo útil: una lección, un cambio, un resultado.'),
]

P = []
n = 1

# 1 · portada
P.append(f"""
<section class='pg claro portada'>
  <img class='logo' src='img/logo.png'>
  <div class='pill lima'>GUÍA GRATIS · PARA TU NEGOCIO</div>
  <h1 class='h-portada' style='font-size:128px'>10 hooks<br>que sí funcionan</h1>
  <div class='mano' style='color:{MAG};font-size:74px;margin:8px 0 26px'>para que no te pasen de largo</div>
  <p class='sub'>Las 10 fórmulas para los primeros 2 segundos, con ejemplos listos para restaurantes, marcas personales y servicios.</p>
  <div class='portada-tubos'>{tubo(MAG, 130, .4, -10, CHAR)}{tubo(LIMA, 130, .7, 0, CHAR)}{tubo(MAG, 130, .9, 12, CHAR)}</div>
  <div class='portada-burbujas'>{burbujas(MAG, LIMA, CHAR)}</div>
  <div class='sello-mini'>grabado con celular,<br>sin superproducción</div>
</section>"""); n += 1

# 2 · qué es un hook y por qué importa
P.append(f"""
<section class='pg oscuro'>
  <div class='pill lima'>ANTES DE EMPEZAR</div>
  <h2 class='blanco'>el hook decide si te ven <span class='mano' style='color:{MAG}'>o te pasan de largo</span></h2>
  <p class='lead claro-txt'>El hook es lo primero que alguien ve, lee y escucha de tu video. En un feed donde todo compite por un segundo de atención, si los primeros 2 segundos no enganchan, el resto no existe.</p>
  <div class='card-osc' style='margin-bottom:22px'>
    <h3>lo que mide Instagram</h3>
    <p class='p-osc'>En 2025, Adam Mosseri, director de Instagram, dijo que las tres señales que más pesan para recomendar un reel son el <b>tiempo de visualización</b>, los <b>likes por alcance</b> y los <b>envíos por alcance</b> (cuánta gente lo manda a alguien más). Un buen hook mueve la primera: si se quedan, el video llega a más gente.</p>
  </div>
  <h3 class='lima-t'>un hook tiene 3 capas (usa las 3 a la vez)</h3>
  <div class='capas'>
    <div><span class='fn'>01</span><b>lo que se ve</b><p>La toma más fuerte en el segundo 0: movimiento, un close-up, tu cara a cámara. Sin logo ni intro.</p></div>
    <div><span class='fn'>02</span><b>lo que se lee</b><p>Texto arriba desde el primer cuadro. Mucha gente ve sin sonido: el texto tiene que entenderse solo.</p></div>
    <div><span class='fn'>03</span><b>lo que se escucha</b><p>Tu primera frase ya es el hook. Nada de "hola, ¿cómo están?".</p></div>
  </div>
  {pie(n, 'oscuro')}
</section>"""); n += 1

# 3 · índice
idx = ''.join(f"<div class='idx'><span class='in'>{i:02d}</span><b>{h['nombre']}</b><span class='im'>{h['mano']}</span></div>" for i, h in enumerate(HOOKS, 1))
P.append(f"""
<section class='pg claro'>
  <div class='pill magenta'>LOS 10 HOOKS</div>
  <h2>escoge uno, <span class='mano' style='color:{MAG}'>rellena los huecos</span> y graba</h2>
  <p class='lead'>Cada hook trae su fórmula con huecos <span class='hueco'>[así]</span>, por qué funciona, tres ejemplos (restaurante, marca personal y servicio), cómo se ve en pantalla y un cuidado.</p>
  <div class='indice'>{idx}</div>
  {pie(n)}
</section>"""); n += 1

for i, h in enumerate(HOOKS, 1):
    tema = 'oscuro' if i % 2 else 'claro'
    ej = ''.join(f"<div class='ej {tema}'><span class='ejl'>{l}</span><p>“{t}”</p></div>" for l, t in h['ej'])
    P.append(f"""
<section class='pg {tema} hookpg'>
  <div class='hk-top'><div class='pill lima'>HOOK N.º {i:02d}</div><span class='hk-num'>{i:02d}</span></div>
  <h1 class='h-hook'>{h['nombre']}</h1>
  <div class='mano' style='color:{MAG};font-size:60px;margin:2px 0 18px'>{h['mano']}</div>
  <div class='formula'><span class='fl'>la fórmula</span>{formula_html(h['formula'])}</div>
  <p class='porque {tema}'><b>Por qué funciona.</b> {h['porque']}</p>
  <div class='ejs'>{ej}</div>
  <div class='duo'>
    <div class='mini {tema}'><h4>cómo se ve en pantalla</h4><p>{h['pantalla']}</p></div>
    <div class='mini {tema} cuid'><h4>cuidado</h4><p>{h['cuidado']}</p></div>
  </div>
  {pie(n, tema)}
</section>"""); n += 1

# cómo elegir
P.append(f"""
<section class='pg claro'>
  <div class='pill lima'>¿CUÁL USO?</div>
  <h2>el hook depende de <span class='mano' style='color:{MAG}'>lo que quieres lograr</span></h2>
  <table class='mes elegir'>
    <tr><th>si quieres…</th><th>usa</th></tr>
    <tr><td>que te encuentre gente nueva</td><td>04 el llamado · 07 el POV · 06 la opinión impopular</td></tr>
    <tr><td>que vean el video completo</td><td>03 la lista con remate · 10 en medio de la historia · 02 lo que nadie dice</td></tr>
    <tr><td>que lo manden a alguien</td><td>07 el POV · 05 resultado primero · 01 el error</td></tr>
    <tr><td>que te escriban o te compren</td><td>08 la pregunta que duele · 04 el llamado · 09 el dato concreto</td></tr>
    <tr><td>que confíen en ti</td><td>09 el dato concreto · 05 resultado primero · 10 en medio de la historia</td></tr>
  </table>
  <div class='tips2'>
    <div><h3>combínalos</h3><p>Los mejores hooks mezclan dos: "Si tienes un restaurante (04), deja de subir tu menú (01)".</p></div>
    <div><h3>prueba y compara</h3><p>Graba la misma idea con dos hooks distintos y publícalos con semanas de diferencia. Mira cuál retuvo más en tus estadísticas.</p></div>
  </div>
  {pie(n)}
</section>"""); n += 1

# checklist + errores
checks = ['Se entiende en 2 segundos y sin sonido.', 'La toma más fuerte va en el segundo 0.', 'El texto está arriba desde el primer cuadro.', 'Tu primera frase ya es el hook (sin "hola").', 'Dice a quién le habla o qué va a ganar.', 'Tiene algo concreto: número, lugar, hora, nombre.', 'El video cumple lo que el hook promete.', 'Cabe en una línea de texto de 6 a 10 palabras.']
ck = ''.join(f"<li><span class='box'></span>{x}</li>" for x in checks)
P.append(f"""
<section class='pg oscuro'>
  <div class='pill lima'>CHECKLIST DEL HOOK</div>
  <h2 class='blanco'>antes de publicar, <span class='mano' style='color:{MAG}'>pásalo por aquí</span></h2>
  <div class='check grande'><ul>{ck}</ul></div>
  <div class='card-osc' style='margin-top:24px'>
    <h3>los 4 hooks que ya no funcionan</h3>
    <ul class='tachas'>
      <li><b>"Hola, ¿cómo están?"</b> Se pierden los 2 segundos más valiosos.</li>
      <li><b>"En este video te voy a enseñar…"</b> Anuncia en vez de enganchar.</li>
      <li><b>El logo animado al inicio.</b> Nadie se queda a ver una marca que no conoce.</li>
      <li><b>Clickbait que no cumples.</b> Te ven una vez y nunca más.</li>
    </ul>
  </div>
  {pie(n, 'oscuro')}
</section>"""); n += 1

# bonus: 20 hooks para copiar
bonus = ['Nadie habla de esto, pero…', 'Esto es lo que haría si empezara de cero.', 'Si solo puedes hacer una cosa esta semana, que sea esta.', 'El error que me costó [X] clientes.', 'Esto parece obvio, hasta que lo ves.', '[Número] segundos para entender [tema].', 'No compres [X] sin ver esto.', 'Te lo explico como si fuera tu primer día.', 'Lo hice mal [número] años. Así lo hago ahora.', 'El antes y después que nadie esperaba.', 'Esto no lo vas a encontrar en ningún curso.', 'Pregunta que más nos hacen: [pregunta].', 'Tu cliente piensa esto, pero no te lo dice.', 'Lo que pasa detrás de [tu producto].', 'Así se ve un día real en [tu negocio].', 'Guárdalo para cuando [situación].', 'Mándaselo a tu amiga que [situación].', 'Probé [X] durante [tiempo]. Esto pasó.', 'La razón por la que [resultado] no es la que crees.', 'Si te identificas con esto, no estás solo.']
bl = ''.join(f"<li><span class='in'>{i:02d}</span>{formula_html(x.replace('[', '[').replace(']', ']'))}</li>" for i, x in enumerate(bonus, 1))
P.append(f"""
<section class='pg claro'>
  <div class='pill magenta'>BONUS</div>
  <h2>20 hooks más <span class='mano' style='color:{MAG}'>para copiar y pegar</span></h2>
  <ul class='bonus'>{bl}</ul>
  {pie(n)}
</section>"""); n += 1

# fuentes
P.append(f"""
<section class='pg oscuro'>
  <div class='pill lima'>DE DÓNDE SALE ESTO</div>
  <h2 class='blanco'>fuentes y <span class='mano' style='color:{MAG}'>cómo usamos esta guía</span></h2>
  <div class='card-osc'>
    <ul class='puntos'>
      <li><b>Señales de Reels:</b> Adam Mosseri (Instagram), serie de videos de enero de 2025, reportada por Social Media Today: tiempo de visualización, likes por alcance y envíos por alcance.</li>
      <li><b>Brecha de curiosidad:</b> la teoría de la "brecha de información" de George Loewenstein (1994), que describe la curiosidad como el impulso de cerrar un hueco entre lo que sabemos y lo que queremos saber.</li>
      <li><b>Las fórmulas y ejemplos:</b> salen de lo que probamos en the formulab con contenido orgánico grabado con celular.</li>
    </ul>
  </div>
  <p class='lead claro-txt' style='margin-top:26px'>No hay un hook mágico que funcione siempre. Úsalos como punto de partida, mide qué retiene a tu audiencia y quédate con lo que funcione para tu negocio.</p>
  {pie(n, 'oscuro')}
</section>"""); n += 1

# cierre
P.append(f"""
<section class='pg magenta-bg cierre'>
  <div class='pill oscuro-pill'>¿LO HACEMOS CONTIGO?</div>
  <h1 class='h-cierre'>el hook es<br>el principio</h1>
  <div class='mano' style='color:{CHAR};font-size:56px;margin:8px 0 26px;max-width:820px;line-height:1.05'>lo que sigue es que tu contenido<br>se antoje de principio a fin</div>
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
.hueco{{font-family:'CV';font-weight:700;color:{MAG};font-size:1.12em;letter-spacing:0;padding:0 4px}}
.p-osc{{font-size:24px;line-height:1.38;color:#e9e6ea}} .lima-t{{color:{LIMA};margin-top:6px}}
.capas{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}} .capas>div{{background:#24242b;border-radius:22px;padding:22px 20px}}
.capas .fn{{font-weight:800;color:{LIMA};font-size:22px;letter-spacing:2px}} .capas b{{display:block;font-size:30px;letter-spacing:-.03em;margin:6px 0 8px}} .capas p{{font-size:20px;line-height:1.32;color:#cfccd2}}
.indice{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.idx{{background:#fff;border:2px solid #ece6ec;border-radius:20px;padding:18px 22px;display:flex;flex-direction:column;gap:2px}}
.idx .in{{font-weight:800;color:{MAG};font-size:22px}} .idx b{{font-size:34px;letter-spacing:-.03em}} .idx .im{{font-family:'CV';font-weight:700;font-size:28px;color:#5E5E68}}
.hk-top{{display:flex;justify-content:space-between;align-items:flex-start}}
.hk-num{{font-weight:800;font-size:170px;line-height:.8;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:4px {MAG};margin-top:-12px}}
.h-hook{{font-size:92px;letter-spacing:-.055em;margin-top:-30px;max-width:700px;line-height:.95}}
.formula{{background:{LIMA};color:{CHAR};border-radius:26px;padding:24px 30px 28px;font-weight:800;font-size:46px;letter-spacing:-.03em;line-height:1.12;margin-bottom:20px}}
.formula .fl{{display:block;font-size:18px;letter-spacing:3px;text-transform:uppercase;margin-bottom:8px;font-weight:700}}
.formula .hueco{{color:{DEEP}}}
.porque{{font-size:25.5px;line-height:1.4;margin-bottom:20px}} .porque.oscuro{{color:#e4e1e6}} .porque b{{color:{MAG}}}
.ejs{{display:grid;gap:10px;margin-bottom:16px}}
.ej{{border-radius:18px;padding:18px 22px;display:flex;gap:16px;align-items:baseline}} .ej.oscuro{{background:#24242b}} .ej.claro{{background:#fff;border:2px solid #ece6ec}}
.ejl{{flex:none;width:170px;font-family:'CV';font-weight:700;font-size:30px;color:{MAG};line-height:1}} .ej p{{font-size:24.5px;line-height:1.3;font-weight:700;letter-spacing:-.01em}}
.duo{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
.mini{{border-radius:20px;padding:18px 22px}} .mini.oscuro{{background:#24242b}} .mini.claro{{background:#fff;border:2px solid #ece6ec}}
.mini h4{{font-weight:800;font-size:25px;letter-spacing:-.01em;margin-bottom:6px;color:{LIMA}}} .mini.claro h4{{color:{DEEP}}}
.mini.cuid h4:before{{content:'× ';color:{MAG}}} .mini p{{font-size:22px;line-height:1.34}} .mini.oscuro p{{color:#dcd9de}}
.elegir td{{font-size:23px}} .elegir td:first-child{{white-space:normal;width:38%}}
.check.grande li{{font-size:24px;margin-bottom:16px}} .check.grande ul{{columns:1}}
.bonus{{list-style:none;columns:2;column-gap:20px}} .bonus li{{break-inside:avoid;background:#fff;border:2px solid #ece6ec;border-radius:16px;padding:13px 16px;margin-bottom:10px;font-size:21px;font-weight:700;line-height:1.25;display:flex;gap:10px}}
.bonus .in{{color:{MAG};font-weight:800;flex:none}}
"""

html = f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>10 hooks que sí funcionan · the formulab</title><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
open(os.path.join(AQUI, 'guia.html'), 'w').write(html)
print(len(P), 'páginas')
