#!/usr/bin/env python3
"""Arma la guía "La fórmula de contenido para restaurantes" (HTML → PDF con Chromium).

Uso: python3 -I construir.py salida.pdf
Páginas 1080×1350 (4:5): se leen bien en el celular cuando se manda por DM.
"""
import sys, os, asyncio

AQUI = os.path.dirname(os.path.abspath(__file__))
MAG, LIMA, CHAR, DEEP, TINT, PAPER = '#EF18D6', '#C8F026', '#19191E', '#B0109F', '#FDE4FA', '#FAF7F9'


def tubo(liquido=MAG, w=90, nivel=0.55, rot=10, trazo='#fff', burbujas=True):
    h = w * 3
    y_liq = 40 + (h - 70) * (1 - nivel)
    b = ''
    if burbujas:
        b = (f"<circle cx='{w*0.42}' cy='{h-60}' r='{w*0.06}' fill='{trazo}'/>"
             f"<circle cx='{w*0.6}' cy='{h-110}' r='{w*0.045}' fill='{trazo}'/>")
    return (f"<svg class='tubo' width='{w}' height='{h}' viewBox='0 0 {w} {h}' style='transform:rotate({rot}deg)'>"
            f"<defs><clipPath id='c{w}{rot}{nivel}'><path d='M{w*.2} 34 L{w*.2} {h-50} Q{w*.2} {h-8} {w/2} {h-8} Q{w*.8} {h-8} {w*.8} {h-50} L{w*.8} 34 Z'/></clipPath></defs>"
            f"<g clip-path='url(#c{w}{rot}{nivel})'><path d='M0 {y_liq} Q{w*.25} {y_liq-10} {w/2} {y_liq} T{w} {y_liq} L{w} {h} L0 {h} Z' fill='{liquido}'/>{b}</g>"
            f"<path d='M{w*.2} 34 L{w*.2} {h-50} Q{w*.2} {h-8} {w/2} {h-8} Q{w*.8} {h-8} {w*.8} {h-50} L{w*.8} 34' stroke='{trazo}' stroke-width='{w*.09}' fill='none' stroke-linejoin='round'/>"
            f"<rect x='{w*.08}' y='14' width='{w*.84}' height='{w*.2}' rx='{w*.1}' stroke='{trazo}' stroke-width='{w*.09}' fill='none'/></svg>")


def burbujas(color1=MAG, color2=LIMA, color3='#fff'):
    return (f"<div class='burb' style='width:46px;height:46px;border:7px solid {color1}'></div>"
            f"<div class='burb' style='width:26px;height:26px;background:{color2};margin-left:60px;margin-top:-10px'></div>"
            f"<div class='burb' style='width:16px;height:16px;border:4px solid {color3};margin-left:20px;margin-top:6px'></div>")


def pie(n, tema='claro'):
    return f"<div class='pie {tema}'><span>the formulab</span><span>la fórmula de contenido para restaurantes</span><span>{n:02d}</span></div>"


def formula_a(num, nombre, mano, lead, porque, pasos, liquido, n):
    li = ''.join(f'<li>{x}</li>' for x in porque)
    ol = ''.join(f'<li><span class="n">{i}</span><span>{x}</span></li>' for i, x in enumerate(pasos, 1))
    return f"""
<section class='pg oscuro'>
  <div class='pill lima'>FÓRMULA N.º {num}</div>
  <h1 class='h-formula'>{nombre}</h1>
  <div class='mano grande' style='color:{MAG}'>{mano}</div>
  <p class='lead claro-txt' style='max-width:780px'>{lead}</p>
  <div class='deco-tubo'>{tubo(liquido, 110, 0.33 * int(num), 12)}</div>
  <div class='cols'>
    <div class='card-osc'><h3>por qué funciona</h3><ul class='puntos'>{li}</ul></div>
    <div class='card-osc'><h3>cómo grabarlo</h3><ol class='pasos'>{ol}</ol></div>
  </div>
  {pie(n, 'oscuro')}
</section>"""


def formula_b(num, nombre, ideas, errores, n, extra=''):
    ide = ''.join(f"<div class='idea'><span class='in'>{i:02d}</span><span>{x}</span></div>" for i, x in enumerate(ideas, 1))
    err = ''.join(f"<li>{x}</li>" for x in errores)
    return f"""
<section class='pg claro'>
  <div class='pill lima'>FÓRMULA N.º {num} · {nombre}</div>
  <h2>10 ideas <span class='mano' style='color:{MAG}'>listas para grabar</span></h2>
  <div class='ideas'>{ide}</div>
  <div class='errores'><h3>errores que conviene evitar</h3><ul class='tachas'>{err}</ul></div>
  {extra}
  {pie(n)}
</section>"""


F01 = dict(
    lead='El close-up de tu platillo es lo que detiene el scroll: en un segundo la persona decide si se le antoja o sigue de largo. Es el contenido que más se guarda y se comparte, porque es el que hace decir <b>"vamos aquí"</b>.',
    porque=['El antojo es visual e inmediato: no hay que explicar nada.', 'Muestra la promesa de tu restaurante sin decir "ven".', 'Es fácil de repetir: tienes un menú entero para grabar.'],
    pasos=['Un solo platillo por video.', 'Llévalo a la luz natural: ventana o terraza, nunca flash.', 'Limpia la lente y el borde del plato.', 'Graba el momento que da hambre: el queso que se estira, la salsa que cae, el vapor.', 'Acércate de verdad, a un palmo del plato.', '3 o 4 tomas de 3 a 5 segundos, desde ángulos distintos.', 'Deja el sonido real: el chisporroteo, el crujido.'],
    ideas=['El platillo más pedido de la casa.', 'El que nadie pide y debería.', 'El primer bocado, en cámara lenta.', 'El corte: pastel, hamburguesa, pan recién horneado.', 'El queso que se estira o la salsa que cae.', 'El postre que se termina en dos minutos.', 'El platillo nuevo del mes, antes que nadie.', 'El combo perfecto: platillo y bebida.', 'Entero, partido y el último bocado.', '"Si solo pides una cosa aquí, que sea esta".'],
    errores=['Grabar la mesa completa de lejos: no se antoja nada.', 'Luz amarilla o de noche sin luz suficiente.', 'Filtros que cambian el color de la comida.', 'Platos sucios o servilletas arrugadas en el cuadro.', 'Videos largos: con 7 a 12 segundos basta.'],
)
F02 = dict(
    lead='Cuando la gente ve todo el trabajo que hay detrás de un platillo, se le antoja todavía más y entiende por qué vale lo que cuesta. El proceso convierte un plato en <b>una historia</b>.',
    porque=['Muestra lo que nadie ve: las horas, la técnica, el cuidado.', 'Le da valor a tu precio sin defenderlo.', 'Te diferencia: dos lugares sirven lo mismo, solo uno lo enseña.'],
    pasos=['Un proceso con principio y final: de la masa al pan.', 'Divídelo en 5 a 8 tomas cortas, de 2 a 3 segundos.', 'Apoya el celular cuando las manos estén ocupadas.', 'Graba de cerca las manos y los ingredientes.', 'Deja el sonido de la cocina: sartén, cuchillo, molcajete.', 'Cierra siempre con el platillo terminado.'],
    ideas=['"Cómo hacemos nuestra salsa", de principio a fin.', 'La masa o el pan desde temprano.', 'La compra en el mercado y el ingrediente especial.', 'El emplatado del platillo estrella.', 'Lo que lleva horas: caldo, marinado, ahumado.', 'Una técnica de la casa en 15 segundos.', 'La cocina antes de abrir, mientras todos preparan.', 'El primer pedido del día, del ticket a la mesa.', 'Lo que no se ve: limpieza, orden, la prueba del chef.', '"Esto no lo hace nadie más": tu detalle distinto.'],
    errores=['Cocina desordenada o sucia en el cuadro.', 'Tomas largas sin cortes: la gente se va.', 'Música fuerte que tapa el sonido real de la cocina.', 'Terminar sin mostrar el platillo final.', 'Enseñar lo que no se debe ver: elige qué mostrar.'],
)
F03 = dict(
    lead='La gente genera confianza, y la confianza es lo que hace que alguien <b>te escriba para reservar</b>. Antes de ir a un lugar nuevo, la gente quiere saber quién está detrás y cómo se la pasan otros ahí.',
    porque=['Las personas conectan con personas, no con logotipos.', 'Ver a otros disfrutando quita el miedo a probar algo nuevo.', 'Tu equipo es lo único que nadie puede copiar.'],
    pasos=['Un video por persona del equipo: nombre, qué hace, desde cuándo, su favorito.', 'Grábalos haciendo lo suyo, no posando.', 'Con clientes, pide permiso antes de grabar y de publicar.', 'Graba reacciones reales: primer bocado, brindis, pastel.', 'Habla tú a cámara de vez en cuando.', 'Las preguntas que te hacen por mensaje son ideas de video.'],
    ideas=['"Conoce a quien hace tus tacos" en 20 segundos.', 'El mesero que se sabe el pedido de cada cliente.', 'El cliente que viene cada semana desde hace años.', 'Un cumpleaños o aniversario en tu mesa (con permiso).', 'La reacción del primer bocado de alguien nuevo.', '"Un día con el equipo", de la apertura al cierre.', 'Tú contando cómo nació el restaurante.', 'Responder la pregunta que más te hacen.', 'El equipo probando el platillo nuevo.', '"Lo que más nos piden y por qué".'],
    errores=['Grabar clientes sin su permiso.', 'Guiones aprendidos de memoria: se siente falso.', 'Solo mostrar al dueño: el equipo también es la marca.', 'Olvidar decir cómo reservar.'],
)

PAGINAS = []

# 1 · portada (fondo claro: el logo siempre va sobre claro)
PAGINAS.append(f"""
<section class='pg claro portada'>
  <img class='logo' src='img/logo.png'>
  <div class='pill lima'>GUÍA GRATIS · PARA RESTAURANTES</div>
  <h1 class='h-portada'>la fórmula<br>de contenido</h1>
  <div class='mano enorme' style='color:{MAG}'>para llenar tus mesas</div>
  <p class='sub'>Las 3 series que hacen que la gente te escriba para reservar, sin depender de promociones.</p>
  <div class='portada-tubos'>{tubo(MAG, 130, .55, -10, CHAR)}{tubo(LIMA, 130, .75, 0, CHAR)}{tubo(MAG, 130, .35, 12, CHAR)}</div>
  <div class='portada-burbujas'>{burbujas(MAG, LIMA, CHAR)}</div>
  <div class='sello-mini'>grabado con celular,<br>sin superproducción</div>
</section>""")

# 2 · la fórmula en una frase
PAGINAS.append(f"""
<section class='pg oscuro'>
  <div class='pill lima'>LA FÓRMULA EN UNA FRASE</div>
  <h2 class='blanco'>sube 3 tipos de contenido, en rotación, cada semana: <span class='mano' style='color:{MAG}'>el antojo, el proceso y la gente.</span></h2>
  <div class='flujo'>
    <div class='fbox'><span class='fn'>01</span><b>el antojo</b><span>detiene el scroll</span></div>
    <div class='flecha'>→</div>
    <div class='fbox'><span class='fn'>02</span><b>el proceso</b><span>le da valor</span></div>
    <div class='flecha'>→</div>
    <div class='fbox'><span class='fn'>03</span><b>la gente</b><span>genera confianza</span></div>
  </div>
  <div class='resultado'><span class='mano' style='color:{CHAR}'>resultado:</span> te escriben para reservar</div>
  <p class='lead claro-txt'>Nadie sigue a un restaurante para ver su menú. Lo sigue porque se le antoja lo que hace, porque le cae bien la gente que lo hace y porque confía en que va a comer rico.</p>
  <div class='como-leer'>
    <h3>cómo usar esta guía</h3>
    <ol class='pasos'><li><span class='n'>1</span><span>Lee las tres fórmulas completas.</span></li><li><span class='n'>2</span><span>Arma tu primer mes con el calendario.</span></li><li><span class='n'>3</span><span>Antes de grabar, repasa cómo grabar con celular.</span></li><li><span class='n'>4</span><span>Antes de publicar, pasa cada video por el checklist.</span></li></ol>
  </div>
  {pie(2, 'oscuro')}
</section>""")

# 3 · el error
PAGINAS.append(f"""
<section class='pg claro'>
  <div class='pill magenta'>EL ERROR</div>
  <h2>la mayoría de las cuentas de restaurantes <span class='mano' style='color:{MAG}'>se ven igual</span></h2>
  <div class='chips-error'>
    <span class='chip tachado' style='transform:rotate(-4deg)'>la foto del menú</span>
    <span class='chip tachado' style='transform:rotate(3deg)'>la promo del martes</span>
    <span class='chip tachado' style='transform:rotate(-2deg)'>el 2x1 del jueves</span>
    <span class='chip tachado' style='transform:rotate(4deg)'>vender todo el día</span>
  </div>
  <p class='lead'>Es contenido que vende en cada post, y por eso la gente lo pasa de largo. Las promociones atraen a quien busca descuento; el contenido atrae a quien busca <b>tu comida</b>.</p>
  <div class='cita'><span class='mano' style='color:{MAG}'>la gente no te sigue para ver tu menú,</span><br>te sigue porque se le antoja lo que haces.</div>
  <div class='dejar'>
    <h3>lo que conviene dejar de hacer</h3>
    <ul class='tachas'>
      <li><b>Subir puras promos.</b> Una de vez en cuando está bien; una cuenta solo de promos se vuelve un volante.</li>
      <li><b>Copiar a otro restaurante.</b> Tu cocina, tu equipo y tu historia son tu diferencia.</li>
      <li><b>Esperar el video perfecto.</b> Grabado con celular y publicado gana a perfecto en borradores.</li>
      <li><b>Desaparecer semanas.</b> La constancia pesa más que un video viral.</li>
    </ul>
  </div>
  {pie(3)}
</section>""")

n = 4
for num, nombre, mano, d, liq in [('01', 'el antojo', 'el plato en close-up', F01, MAG), ('02', 'el proceso', 'detrás de la cocina', F02, LIMA), ('03', 'la gente', 'tu equipo y tus clientes', F03, MAG)]:
    PAGINAS.append(formula_a(num, nombre, mano, d['lead'], d['porque'], d['pasos'], liq, n)); n += 1
    extra = ''
    if num == '03':
        extra = f"<div class='dm'><span>¿tienen mesa para hoy?</span></div>"
    PAGINAS.append(formula_b(num, nombre.upper(), d['ideas'], d['errores'], n, extra)); n += 1

# calendario
PAGINAS.append(f"""
<section class='pg claro'>
  <div class='pill lima'>EL CALENDARIO</div>
  <h2>3 videos por semana, <span class='mano' style='color:{MAG}'>12 al mes</span></h2>
  <p class='lead'>Uno de cada fórmula y se repite la rotación. Es suficiente para que tu cuenta se mueva sin que grabar se vuelva un segundo trabajo.</p>
  <div class='semana'>
    <div class='dia'><span class='dn'>lunes</span><span class='df'>02 · el proceso</span><span class='dp'>arranca la semana mostrando el trabajo</span></div>
    <div class='dia'><span class='dn'>miércoles</span><span class='df'>03 · la gente</span><span class='dp'>confianza para planear la salida</span></div>
    <div class='dia acento'><span class='dn'>viernes</span><span class='df'>01 · el antojo</span><span class='dp'>justo cuando se decide a dónde ir</span></div>
  </div>
  <h3 class='mt'>tu primer mes</h3>
  <table class='mes'>
    <tr><th></th><th>lunes · proceso</th><th>miércoles · gente</th><th>viernes · antojo</th></tr>
    <tr><td>sem 1</td><td>Cómo hacemos nuestra salsa</td><td>Conoce a quien cocina</td><td>El platillo más pedido</td></tr>
    <tr><td>sem 2</td><td>La cocina antes de abrir</td><td>El cliente de cada semana</td><td>El corte del postre</td></tr>
    <tr><td>sem 3</td><td>El ingrediente del mercado</td><td>Cómo nació el lugar</td><td>El primer bocado en cámara lenta</td></tr>
    <tr><td>sem 4</td><td>El emplatado estrella</td><td>La pregunta que más te hacen</td><td>El que nadie pide y debería</td></tr>
  </table>
  <div class='tips2'>
    <div><h3>graba en lote</h3><p>Una mañana a la semana, antes de abrir, para los tres videos. Graba de más: las tomas extra te salvan los días sin tiempo.</p></div>
    <div><h3>después del primer mes</h3><p>Sube a 4 o 5 por semana. Haz más de lo que más se guardó y compartió, y vuélvelo serie fija: "el platillo del viernes".</p></div>
  </div>
  {pie(n)}
</section>"""); n += 1

# cómo grabar
cards = [('luz', ['Luz natural primero: ventana, terraza o puerta abierta.', 'Nada de focos amarillos, luces mezcladas ni flash.', 'De noche, acércate a la luz más blanca del lugar.']),
         ('encuadre', ['Siempre vertical, pantalla completa.', 'Deja aire arriba y abajo para textos y botones.', 'Comida: de cerca. Personas: de la cintura para arriba.']),
         ('sonido', ['Si alguien habla: lugar sin ruido o micrófono de solapa.', 'El sonido real de la cocina vale oro.', 'La música, bajita y desde la app.']),
         ('tomas', ['Cortas: de 2 a 5 segundos.', 'De 3 a 8 tomas por video, ángulos distintos.', 'Mano firme o celular apoyado; movimientos lentos.']),
         ('los primeros 2 segundos', ['La toma más fuerte va primero, sin logo ni intro.', 'Un texto arriba que diga de qué trata.', 'Si alguien habla, la primera frase es el gancho.']),
         ('texto y edición', ['Textos de 3 a 6 palabras, grandes y legibles.', 'Subtítulos cuando alguien habla.', 'Cambio de toma cada 1.5 a 3 s; color natural, sin filtros.'])]
cg = ''.join(f"<div class='gcard'><h3>{t}</h3><ul class='puntos'>{''.join(f'<li>{x}</li>' for x in xs)}</ul></div>" for t, xs in cards)
PAGINAS.append(f"""
<section class='pg oscuro'>
  <div class='pill lima'>CÓMO GRABAR CON CELULAR</div>
  <h2 class='blanco'>sin cámara ni equipo: <span class='mano' style='color:{MAG}'>lo que se nota es el cuidado</span></h2>
  <div class='grid6'>{cg}</div>
  <img class='st-mano' src='img/mano-camara.png'>
  {pie(n, 'oscuro')}
</section>"""); n += 1

# hooks
def hooks(titulo, xs, color):
    return f"<div class='hook'><div class='pill' style='background:{color};color:{CHAR}'>{titulo}</div>{''.join(f'<p>“{x}”</p>' for x in xs)}</div>"
PAGINAS.append(f"""
<section class='pg claro'>
  <div class='pill magenta'>HOOKS PARA COPIAR</div>
  <h2>dilo en menos de <span class='mano' style='color:{MAG}'>2 segundos</span></h2>
  <p class='lead'>Cópialos tal cual o cambia el platillo y el nombre. Van arriba, en texto, desde el primer cuadro.</p>
  <div class='hooks'>
    {hooks('01 · EL ANTOJO', ['Si solo pides una cosa aquí, que sea esta', 'El platillo que más piden y nadie se arrepiente', 'Esto pasa cuando partes nuestro [platillo]', 'No lo veas con hambre', 'El que nadie pide y debería'], LIMA)}
    {hooks('02 · EL PROCESO', ['Esto lleva [X] horas y así se hace', 'Lo que no ves de tu [platillo] favorito', '5 am en nuestra cocina', 'Nuestra salsa, de principio a fin', 'Por esto nuestro [platillo] sabe diferente'], TINT)}
    {hooks('03 · LA GENTE', ['Conoce a quien hace tus [platillo]', 'Viene cada semana desde [año]', 'La pregunta que más nos hacen', 'Así empezó este lugar', 'Su primer bocado aquí'], LIMA)}
  </div>
  {pie(n)}
</section>"""); n += 1

# captions + checklist
checks = ['Los primeros 2 segundos muestran lo más fuerte, sin intro.', 'Hay un texto arriba que dice de qué trata.', 'Vertical, con buena luz y la lente limpia.', 'La comida se ve de su color real, sin filtros.', 'Tomas de 2 a 5 segundos, sin silencios.', 'Subtítulos si alguien habla.', 'Música bajita que no tapa la voz ni la cocina.', 'Textos lejos de los bordes y de los botones.', 'Todas las personas que salen dieron permiso.', 'El caption trae un detalle extra y una invitación.', 'Le toca a la fórmula correcta del calendario.']
ck = ''.join(f"<li><span class='box'></span>{x}</li>" for x in checks)
PAGINAS.append(f"""
<section class='pg claro'>
  <div class='pill lima'>CAPTIONS</div>
  <h2 class='h-sm'>una frase que se antoje + <span class='mano' style='color:{MAG}'>un detalle que no se ve</span> + una invitación</h2>
  <div class='captions'>
    <div class='cap'><b>antojo</b>“El [platillo] que se termina primero cada viernes. Lo hacemos con [ingrediente] y se sirve recién hecho. Escríbenos por mensaje para apartar tu mesa.”</div>
    <div class='cap'><b>proceso</b>“Nuestra salsa lleva [X] horas y [ingrediente] del mercado de [lugar]. Por eso sabe así. ¿Ya la probaste?”</div>
    <div class='cap'><b>gente</b>“Ella es [nombre] y lleva [X] años en nuestra cocina. Su favorito del menú: [platillo]. Ven a saludarla.”</div>
  </div>
  <div class='check'><h3>checklist antes de publicar</h3><ul>{ck}</ul></div>
  {pie(n)}
</section>"""); n += 1

# cierre
PAGINAS.append(f"""
<section class='pg magenta-bg cierre'>
  <div class='pill oscuro-pill'>¿LO HACEMOS CONTIGO?</div>
  <h1 class='h-cierre'>la fórmula de<br>tu restaurante</h1>
  <div class='mano' style='color:{CHAR};font-size:56px;margin:8px 0 26px;max-width:800px;line-height:1.05'>grabada con celular,<br>editada para que se antoje</div>
  <div class='pasos-cierre'>
    <div><span class='fn'>01</span><b>diagnóstico</b><p>Revisamos tu cuenta y lo que hace único a tu restaurante.</p></div>
    <div><span class='fn'>02</span><b>tu fórmula</b><p>Tus series de antojo, proceso y gente con un calendario a tu medida.</p></div>
    <div><span class='fn'>03</span><b>producción</b><p>Grabamos y editamos contigo, o le enseñamos a tu equipo.</p></div>
  </div>
  <div class='cta'>escríbenos por mensaje directo</div>
  <div class='logo-card'><img src='img/logo.png'><span>contenido orgánico que no se siente planeado.</span></div>
  <div class='cierre-tubo'>{tubo(LIMA, 100, .6, 14, CHAR)}</div>
</section>""")

CSS = f"""
@font-face {{font-family:'IT';font-weight:300;src:url(fonts/inter-tight-latin-300-normal.woff2)}}
@font-face {{font-family:'IT';font-weight:400;src:url(fonts/inter-tight-latin-400-normal.woff2)}}
@font-face {{font-family:'IT';font-weight:700;src:url(fonts/inter-tight-latin-700-normal.woff2)}}
@font-face {{font-family:'IT';font-weight:800;src:url(fonts/inter-tight-latin-800-normal.woff2)}}
@font-face {{font-family:'IT';font-weight:400;src:url(fonts/inter-tight-latin-ext-400-normal.woff2);unicode-range:U+0100-024F,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20CF}}
@font-face {{font-family:'CV';font-weight:700;src:url(fonts/caveat-latin-700-normal.woff2)}}
@page {{size:1080px 1350px;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'IT',Helvetica,Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:1080px;height:1350px;position:relative;overflow:hidden;padding:84px 84px 120px;page-break-after:always;break-after:page}}
.claro{{background:{PAPER};color:{CHAR}}} .oscuro{{background:{CHAR};color:#fff}} .magenta-bg{{background:{MAG};color:{CHAR}}}
.pill{{display:inline-block;font-weight:700;font-size:21px;letter-spacing:4px;padding:11px 24px;border-radius:40px;text-transform:uppercase}}
.pill.lima{{background:{LIMA};color:{CHAR}}} .pill.magenta{{background:{MAG};color:{CHAR}}} .oscuro-pill{{background:{CHAR};color:{LIMA}}}
h1,h2{{font-weight:800;letter-spacing:-.045em;line-height:.95}}
h2{{font-size:76px;margin:30px 0 22px}} h2.h-sm{{font-size:60px}} .blanco{{color:#fff}}
h3{{font-weight:800;font-size:30px;letter-spacing:-.02em;margin-bottom:14px}}
.mano{{font-family:'CV',cursive;font-weight:700;letter-spacing:0;display:inline-block;transform:rotate(-3deg)}}
.mano.grande{{font-size:68px;margin:6px 0 18px}} .mano.enorme{{font-size:96px;margin:4px 0 26px}}
.lead{{font-size:29px;line-height:1.38;max-width:860px;margin-bottom:28px}} .claro-txt{{color:#e9e6ea}}
.pie{{position:absolute;left:84px;right:84px;bottom:46px;display:flex;justify-content:space-between;font-size:19px;letter-spacing:1px;font-weight:700}}
.pie.claro{{color:#5E5E68}} .pie.oscuro{{color:#8b8b96}} .pie span:last-child{{color:{MAG}}}
.tubo{{display:block}}
.burb{{border-radius:50%}}
/* portada */
.portada{{padding-top:72px}} .portada .logo{{width:330px;display:block;margin-bottom:120px}}
.h-portada{{font-size:150px;margin-top:30px;letter-spacing:-.055em}}
.sub{{font-size:32px;line-height:1.35;max-width:540px;color:#3a3a42}}
.portada-tubos{{position:absolute;right:60px;bottom:90px;display:flex;gap:10px;align-items:flex-end}}
.portada-burbujas{{position:absolute;right:120px;bottom:520px}}
.sello-mini{{position:absolute;left:84px;bottom:90px;font-family:'CV';font-weight:700;font-size:44px;color:{MAG};transform:rotate(-3deg);line-height:1}}
/* flujo */
.flujo{{display:flex;align-items:center;gap:14px;margin:34px 0 22px}}
.fbox{{flex:1;border:2.5px solid #3a3a44;border-radius:26px;padding:26px 24px;display:flex;flex-direction:column;gap:6px}}
.fbox .fn,.pasos-cierre .fn{{font-weight:800;color:{LIMA};font-size:24px;letter-spacing:2px}} .fbox b{{font-size:40px;letter-spacing:-.03em}} .fbox span:last-child{{font-size:23px;color:#bdbac0}}
.flecha{{font-size:40px;color:{MAG};font-weight:800}}
.resultado{{background:{LIMA};color:{CHAR};border-radius:26px;padding:22px 30px;font-size:40px;font-weight:800;letter-spacing:-.03em;margin-bottom:40px}}
.resultado .mano{{font-size:48px;margin-right:10px}}
.como-leer{{background:#24242b;border-radius:26px;padding:30px 34px}}
/* listas */
ul.puntos{{list-style:none}} ul.puntos li{{font-size:24px;line-height:1.35;padding-left:30px;position:relative;margin-bottom:12px}}
ul.puntos li:before{{content:'';position:absolute;left:0;top:11px;width:13px;height:13px;border-radius:50%;background:{MAG}}}
ol.pasos{{list-style:none}} ol.pasos li{{display:flex;gap:14px;font-size:24px;line-height:1.32;margin-bottom:11px}}
ol.pasos .n{{flex:none;width:36px;height:36px;border-radius:50%;background:{LIMA};color:{CHAR};font-weight:800;font-size:19px;display:flex;align-items:center;justify-content:center;margin-top:-2px}}
/* fórmula A */
.h-formula{{font-size:150px;margin-top:34px;letter-spacing:-.055em}}
.deco-tubo{{position:absolute;right:96px;top:120px}}
.cols{{display:grid;grid-template-columns:1fr 1.15fr;gap:22px}}
.card-osc{{background:#24242b;border-radius:26px;padding:30px 28px}} .card-osc h3{{color:{LIMA}}}
/* fórmula B */
.ideas{{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:28px}}
.idea{{background:#fff;border:2px solid #ece6ec;border-radius:20px;padding:16px 20px;display:flex;gap:14px;align-items:flex-start;font-size:23px;line-height:1.28;min-height:92px}}
.idea .in{{font-weight:800;color:{MAG};font-size:22px;flex:none;margin-top:1px}}
.errores{{background:{CHAR};color:#fff;border-radius:26px;padding:28px 32px}} .errores h3{{color:{LIMA}}}
ul.tachas{{list-style:none}} ul.tachas li{{font-size:23px;line-height:1.32;padding-left:40px;position:relative;margin-bottom:10px}}
ul.tachas li:before{{content:'×';position:absolute;left:0;top:-6px;font-weight:800;font-size:34px;color:{MAG}}}
.dm{{position:absolute;right:84px;top:92px;transform:rotate(3deg)}} .dm span{{display:block;background:#fff;border-radius:34px 34px 34px 8px;padding:16px 26px;font-weight:700;font-size:26px;box-shadow:0 10px 30px rgba(25,25,30,.15)}}
/* error */
.chips-error{{display:flex;flex-wrap:wrap;gap:18px 20px;margin:14px 0 36px}}
.chip{{background:{CHAR};color:#fff;font-weight:700;font-size:34px;letter-spacing:-.02em;padding:14px 30px 18px;border-radius:22px;position:relative}}
.chip.tachado{{color:#a9a7ad}} .chip.tachado:after{{content:'';position:absolute;left:18px;right:18px;top:50%;height:7px;margin-top:-2px;border-radius:7px;background:{MAG};transform:rotate(-2deg)}}
.cita{{font-size:42px;font-weight:800;letter-spacing:-.03em;line-height:1.15;margin:8px 0 38px}} .cita .mano{{font-size:52px}}
.dejar{{background:#fff;border:2px solid #ece6ec;border-radius:26px;padding:28px 32px}}
/* calendario */
.semana{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:12px}}
.dia{{border-radius:24px;background:#fff;border:2px solid #ece6ec;padding:22px 22px;display:flex;flex-direction:column;gap:4px}}
.dia.acento{{background:{MAG};border-color:{MAG}}} .dn{{font-family:'CV';font-weight:700;font-size:40px;color:{MAG}}} .dia.acento .dn{{color:{CHAR}}}
.df{{font-weight:800;font-size:28px;letter-spacing:-.02em}} .dp{{font-size:20px;color:#5E5E68;line-height:1.25}} .dia.acento .dp{{color:{CHAR}}}
.mt{{margin-top:26px}}
table.mes{{width:100%;border-collapse:separate;border-spacing:0 8px;font-size:21px}}
table.mes th{{text-align:left;font-size:18px;letter-spacing:1.5px;text-transform:uppercase;color:#5E5E68;padding:0 12px}}
table.mes td{{background:#fff;padding:14px 12px;line-height:1.25}} table.mes td:first-child{{background:{LIMA};font-weight:800;border-radius:14px 0 0 14px;white-space:nowrap}} table.mes td:last-child{{border-radius:0 14px 14px 0}}
.tips2{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}} .tips2>div{{background:{CHAR};color:#fff;border-radius:24px;padding:24px 26px}} .tips2 h3{{color:{LIMA};font-size:26px}} .tips2 p{{font-size:21px;line-height:1.35}}
/* grabar */
.grid6{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.gcard{{background:#24242b;border-radius:24px;padding:24px 24px 14px}} .gcard h3{{color:{LIMA};font-size:27px}} .gcard ul.puntos li{{font-size:21.5px;margin-bottom:9px}}
.st-mano{{position:absolute;right:40px;top:40px;width:200px;transform:rotate(8deg)}}
/* hooks */
.hooks{{display:grid;grid-template-columns:1fr;gap:16px}}
.hook{{background:#fff;border:2px solid #ece6ec;border-radius:24px;padding:22px 28px}} .hook .pill{{font-size:18px;padding:8px 18px;margin-bottom:10px}}
.hook p{{font-size:24px;line-height:1.3;font-weight:700;letter-spacing:-.01em;margin:6px 0}}
/* captions */
.captions{{display:grid;gap:12px;margin-bottom:22px}} .cap{{background:#fff;border:2px solid #ece6ec;border-radius:22px;padding:18px 24px;font-size:22px;line-height:1.33}}
.cap b{{display:block;font-family:'CV';font-size:36px;color:{MAG};margin-bottom:2px}}
.check{{background:{CHAR};color:#fff;border-radius:26px;padding:26px 30px}} .check h3{{color:{LIMA}}}
.check ul{{list-style:none;columns:2;column-gap:28px}} .check li{{font-size:20px;line-height:1.3;display:flex;gap:12px;margin-bottom:12px;break-inside:avoid}}
.check .box{{flex:none;width:24px;height:24px;border:3px solid {LIMA};border-radius:6px;margin-top:1px}}
/* cierre */
.h-cierre{{font-size:122px;margin-top:34px;letter-spacing:-.055em}}
.pasos-cierre{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:10px 0 28px}}
.pasos-cierre>div{{background:{CHAR};color:#fff;border-radius:24px;padding:24px 22px}} .pasos-cierre b{{display:block;font-size:32px;letter-spacing:-.03em;margin:6px 0 8px}} .pasos-cierre p{{font-size:21px;line-height:1.3;color:#dcd9de}}
.cta{{display:inline-block;background:{LIMA};color:{CHAR};font-weight:800;font-size:40px;letter-spacing:-.03em;padding:20px 36px;border-radius:50px}}
.logo-card{{position:absolute;left:84px;right:84px;bottom:70px;background:{PAPER};border-radius:28px;padding:30px 36px;display:flex;align-items:center;gap:30px}}
.logo-card img{{width:300px}} .logo-card span{{font-family:'CV';font-weight:700;font-size:40px;color:{MAG};line-height:1.05;transform:rotate(-2deg)}}
.cierre-tubo{{position:absolute;right:110px;top:800px}}
"""

html = f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>La fórmula de contenido para restaurantes · the formulab</title><style>{CSS}</style></head><body>{''.join(PAGINAS)}</body></html>"
open(os.path.join(AQUI, 'guia.html'), 'w').write(html)


async def pdf(out):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        await pg.goto('file://' + os.path.join(AQUI, 'guia.html'))
        await pg.evaluate('document.fonts.ready')
        await pg.wait_for_timeout(400)
        await pg.pdf(path=out, width='1080px', height='1350px', print_background=True, prefer_css_page_size=True)
        await b.close()

if len(sys.argv) > 1:
    asyncio.run(pdf(sys.argv[1]))
    print('PDF:', sys.argv[1], len(PAGINAS), 'páginas')
