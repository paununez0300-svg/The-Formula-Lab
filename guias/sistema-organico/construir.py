#!/usr/bin/env python3
"""Arma la guía "el sistema de contenido orgánico, de la idea al video" (lo que se manda a quien comenta ORGÁNICO en el reel 05).

Reusa el diseño de la guía de restaurantes (base) y las clases de la guía de CapCut.
Uso: python3 construir.py && node pdf.js salida.pdf
"""
import os, importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))


def cargar(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


base = cargar('base', os.path.join(AQUI, '..', 'plan-restaurantes', 'construir.py'))
capcut = cargar('capcut', os.path.join(AQUI, '..', '3-ajustes-capcut', 'construir.py'))
MAG, LIMA, CHAR, DEEP, TINT, PAPER = base.MAG, base.LIMA, base.CHAR, base.DEEP, base.TINT, base.PAPER
tubo, burbujas = base.tubo, base.burbujas


def pie(n, tema='claro'):
    return f"<div class='pie {tema}'><span>the formulab</span><span>el sistema de contenido orgánico</span><span>{n:02d}</span></div>"


def lista(items, tema):
    return ''.join(f"<li><span class='pn'>{i}</span><p>{x}</p></li>" for i, x in enumerate(items, 1))


PASOS = [
    dict(n='1', nombre='una idea que se vuelve serie', mano='deja de pensar en posts sueltos', emoji='💡',
         idea='Un post suelto se olvida. Una serie se espera. Elige un tema que puedas contar en muchos capítulos, ponle nombre y numera cada video: la gente vuelve por el siguiente y el algoritmo entiende de qué eres.',
         pasos=['Escribe 3 cosas que tu cliente siempre te pregunta.',
                'Elige la que puedas contar en al menos 6 capítulos distintos.',
                'Ponle un nombre corto a la serie (ej. "lo que nadie te dice de…", "un día en…", "errores que veo cada semana").',
                'Haz la lista de los 6 capítulos de esta semana: un título de 5–8 palabras por video.'],
         ejemplos=[('restaurante', '"de dónde sale tu plato": un ingrediente por capítulo, del mercado a la mesa'), ('marca personal', '"lo que aprendí cobrando": un error de dinero por capítulo'), ('servicio', '"antes de contratar a…": una pregunta que deberías hacer por capítulo')],
         tip='Si te cuesta encontrar 6 capítulos, la serie es muy chica. Si salen 30 sin pensar, divídela en dos.'),
    dict(n='6', nombre='guiones de una sola vez', mano='como si dirigieras una película', emoji='✍️',
         idea='Escribir los 6 en una sola sentada (unas 2 horas) es lo que hace que el sistema funcione: ya no te sientas cada día a pensar qué subir. Y cada guion se escribe como una película, no como una lista.',
         pasos=['<b>Empieza en medio de la historia.</b> Una escena con tensión desde el segundo 0, sin "hola" ni "en este video te voy a enseñar".',
                '<b>Sube la tensión con conectores:</b> "y eso que…", "pero…", "así que…", "y ahí…", "porque…". Cada frase complica la anterior.',
                '<b>Revela el tema tarde,</b> cuando ya se entendió por qué importa.',
                '<b>Entrega el valor en el clímax</b> (los pasos, la comparación, el dato) y cierra con un eco del inicio.',
                '<b>CTA corto</b> al final: una sola acción (comenta, guarda, manda).'],
         ejemplos=[('arranque plano', '"Hoy te voy a hablar de por qué es importante el contenido orgánico."'), ('arranque de película', '"Llevas dos años pagándole a una agencia. Y el mes que dejas de pagar… tu Instagram se queda en silencio."')],
         tip='Lee el guion en voz alta. Si en algún punto dirías "bueno, y luego…", ahí falta un conector o sobra una frase.'),
    dict(n='1', nombre='día de grabación', mano='todo con celular', emoji='🎥',
         idea='Grabar los 6 videos el mismo día te ahorra arreglarte, acomodar la luz y "entrar en modo cámara" seis veces. Con celular basta: lo que importa es la luz, el audio y tener tomas de sobra.',
         pasos=['Ponte de frente a una ventana (luz natural de frente, nunca a tu espalda).',
                'Graba vertical, a la altura de tus ojos, con la cámara trasera si puedes.',
                'Micrófono de solapa o el celular a unos 20 cm de tu boca, en un cuarto sin eco.',
                'Cada guion en 2–3 tomas: cerca, lejos y de lado. Deja 1 segundo de silencio al inicio y al final.',
                'Cambia de blusa o de lugar entre videos para que no parezcan grabados el mismo día.',
                'Antes de guardar el celular, graba 10 tomas de apoyo: manos, detalles, tu espacio, tu equipo trabajando.'],
         ejemplos=[], tip='Si un guion no te sale natural después de 3 intentos, el problema es el guion, no tú. Reescribe la primera frase.'),
    dict(n='1', nombre='día de edición', mano='cortes, texto y sonido', emoji='✂️',
         idea='La creatividad vive en la edición. Con un estilo definido (tus fuentes, colores y sonidos), editar 6 videos en un día es posible porque ya no decides cada cosa desde cero.',
         pasos=['<b>Corta en movimiento, nunca en silencio:</b> quita pausas y cambia de toma en un gesto o al terminar una frase.',
                '<b>El inicio va rápido:</b> en los primeros 3 segundos, 3 o 4 cambios de plano.',
                '<b>El texto entra con el corte:</b> cada plano trae su texto, máximo 6 palabras, dentro de la zona segura.',
                '<b>Subtítulos palabra por palabra,</b> sencillos y revisados uno por uno.',
                '<b>Apariciones rápidas</b> (tipo pop) y un solo lenguaje de sonidos, bajito, que acompañe sin distraer.',
                '<b>Exporta en 1080p</b> y sube con wifi en la máxima calidad.'],
         ejemplos=[], tip='Haz una plantilla con tus textos, colores y sonidos la primera vez. Los siguientes videos son duplicar y cambiar palabras.'),
]

SEMANA = [('lunes', 'idea de la serie + 6 guiones', 'publica el capítulo 1'), ('martes', 'día de grabación 🎥', 'publica el capítulo 2'), ('miércoles', 'día de edición ✂️', 'publica el capítulo 3'), ('jueves', 'responde comentarios y mensajes', 'publica el capítulo 4'), ('viernes', 'anota qué funcionó', 'publica el capítulo 5'), ('sábado', 'descansa', 'publica el capítulo 6'), ('domingo', 'descansa de verdad', '—')]

MEDIR = [('tiempo de visualización', 'cuánto se quedan. Si se van en los primeros 3 segundos, el problema es el inicio.'), ('envíos', 'cuánta gente lo manda a alguien más. Es la señal de que tu video "se siente" para otra persona.'), ('guardados', 'cuánta gente quiere volver a verlo. Es la señal de que diste valor de verdad.'), ('mensajes', 'cuánta gente te escribe. Es la que más se parece a un cliente.')]

ERRORES = ['Publicar sin serie: videos sueltos que nadie espera.', 'Empezar con "hola" o explicando de qué va el video.', 'Anunciar lo que viene ("quédate hasta el final") en lugar de contarlo bien.', 'Cambiar de tema cada semana porque "no funcionó" un video.', 'Medir solo likes y seguidores, y no mensajes ni guardados.', 'Copiar tendencias que no tienen nada que ver con tu negocio.']

P = []
n = 1

P.append(f"""
<section class='pg claro portada'>
  <img class='logo' src='img/logo.png'>
  <div class='pill lima'>GUÍA GRATIS · CONTENIDO ORGÁNICO</div>
  <h1 class='h-portada' style='font-size:118px'>el sistema<br>de contenido</h1>
  <div class='mano' style='color:{MAG};font-size:74px;margin:8px 0 26px'>de la idea al video 🎬</div>
  <p class='sub'>Cómo pasar de pagar cada mes para que te vean a tener 6 videos por semana que siguen trabajando aunque dejes de pagar. Paso a paso, con celular y sin pauta.</p>
  <div class='portada-tubos'>{tubo(MAG, 130, .4, -10, CHAR)}{tubo(LIMA, 130, .7, 0, CHAR)}{tubo(MAG, 130, .9, 12, CHAR)}</div>
  <div class='portada-burbujas'>{burbujas(MAG, LIMA, CHAR)}</div>
  <div class='sello-mini'>grabado con celular,<br>sin superproducción</div>
</section>"""); n += 1

P.append(f"""
<section class='pg oscuro'>
  <div class='pill lima'>ANTES DE EMPEZAR</div>
  <h2 class='blanco'>el mes que dejas de pagar, <span class='mano' style='color:{MAG}'>¿qué queda?</span></h2>
  <p class='lead claro-txt'>Con pauta y con una agencia tradicional, la atención se renta: mientras pagas te ven, y cuando dejas de pagar se apaga. El contenido orgánico funciona al revés: cada video que subes se queda, se comparte, se guarda y sigue trayendo gente meses después.</p>
  <table class='mes tabla-dif'>
    <tr><th></th><th>agencia tradicional ❌</th><th>contenido orgánico ✅</th></tr>
    <tr><td>pagas</td><td>cada mes, para siempre</td><td>un sistema + tu tiempo</td></tr>
    <tr><td>si paras</td><td>desapareces</td><td>tus videos siguen trabajando</td></tr>
    <tr><td>quién habla</td><td>un logo</td><td>tú y tu equipo</td></tr>
    <tr><td>la confianza</td><td>se renta</td><td>se construye</td></tr>
  </table>
  <p class='nota'>No es que la pauta no sirva: funciona mucho mejor cuando ya tienes contenido que se siente real. Este sistema es esa base.</p>
  {pie(n, 'oscuro')}
</section>"""); n += 1

resumen = ''.join(f"<div><span class='fn'>{p['n']}</span><b>{p['nombre']} {p['emoji']}</b><p>{p['mano']}</p></div>" for p in PASOS)
P.append(f"""
<section class='pg claro'>
  <div class='pill magenta'>EL SISTEMA</div>
  <h2>4 pasos, <span class='mano' style='color:{MAG}'>una semana</span></h2>
  <p class='lead'>Todo el sistema cabe en una frase: <b>una idea que se vuelve serie, seis guiones de una vez, un día de grabación y un día de edición.</b> El resultado: 6 reels por semana, sin pauta.</p>
  <div class='resumen'>{resumen}</div>
  <div class='resultado-org'>= 6 reels por semana, sin pauta 🌱</div>
  {pie(n)}
</section>"""); n += 1

for i, p in enumerate(PASOS, 1):
    tema = 'oscuro' if i % 2 else 'claro'
    ej = ''.join(f"<div class='ej {tema}'><span class='ejl'>{l}</span><p>{t}</p></div>" for l, t in p['ejemplos'])
    P.append(f"""
<section class='pg {tema} hookpg'>
  <div class='hk-top'><div class='pill lima'>PASO {i:02d}</div><span class='hk-num'>{p['n']}</span></div>
  <h1 class='h-hook'>{p['nombre']} {p['emoji']}</h1>
  <div class='mano' style='color:{MAG};font-size:56px;margin:2px 0 14px'>{p['mano']}</div>
  <p class='porque {tema}'>{p['idea']}</p>
  <div class='formula' style='font-size:30px;padding:20px 26px 22px'><span class='fl'>cómo hacerlo</span><ol class='pasos2'>{lista(p['pasos'], tema)}</ol></div>
  {f"<div class='ejs'>{ej}</div>" if ej else ''}
  <div class='mini {tema}'><h4>tip</h4><p>{p['tip']}</p></div>
  {pie(n, tema)}
</section>"""); n += 1

sem = ''.join(f"<tr><td>{d}</td><td>{a}</td><td>{b}</td></tr>" for d, a, b in SEMANA)
P.append(f"""
<section class='pg claro'>
  <div class='pill magenta'>TU SEMANA</div>
  <h2>así se ve <span class='mano' style='color:{MAG}'>en el calendario</span></h2>
  <table class='mes semana-t'><tr><th>día</th><th>trabajas en</th><th>publicas</th></tr>{sem}</table>
  <div class='tips2'>
    <div><h3>la primera semana</h3><p>Graba y edita, pero publica cuando ya tengas los 6 listos. Así nunca te atrasas.</p></div>
    <div><h3>a la misma hora</h3><p>Publica más o menos a la misma hora; revisa en tus estadísticas cuándo está conectada tu audiencia.</p></div>
  </div>
  {pie(n)}
</section>"""); n += 1

med = ''.join(f"<div class='hack oscuro'><span class='hn'>{i:02d}</span><div><b>{t}</b><p>{d}</p></div></div>" for i, (t, d) in enumerate(MEDIR, 1))
P.append(f"""
<section class='pg oscuro'>
  <div class='pill lima'>CADA MES</div>
  <h2 class='blanco'>qué medir <span class='mano' style='color:{MAG}'>(y qué ignorar)</span></h2>
  <div class='hacks'>{med}</div>
  <p class='lead claro-txt' style='margin-top:20px'>Cada mes, mira cuál serie tuvo más envíos, guardados y mensajes. <b>Esa se queda. La que menos, se corta.</b> Los seguidores llegan solos cuando las series funcionan.</p>
  <p class='nota'>Adam Mosseri, director de Instagram, dijo en 2025 que el tiempo de visualización y los envíos por alcance están entre las señales que más pesan para recomendar un reel.</p>
  {pie(n, 'oscuro')}
</section>"""); n += 1

er = ''.join(f"<li><span class='box'></span>{x}</li>" for x in ERRORES)
P.append(f"""
<section class='pg claro'>
  <div class='pill magenta'>LO QUE NO</div>
  <h2>los errores que <span class='mano' style='color:{MAG}'>apagan el sistema</span></h2>
  <div class='check grande errores-l'><ul>{er}</ul></div>
  <div class='mini claro' style='margin-top:24px'><h4>lo más importante</h4><p>El contenido orgánico se acumula. Un video no cambia tu negocio; seis por semana durante tres meses, sí. Dale tiempo a tus series antes de decidir que "no funciona".</p></div>
  {pie(n)}
</section>"""); n += 1

P.append(f"""
<section class='pg magenta-bg cierre'>
  <div class='pill oscuro-pill'>¿LO HACEMOS CONTIGO?</div>
  <h1 class='h-cierre'>tu negocio<br>tiene historia</h1>
  <div class='mano' style='color:{CHAR};font-size:56px;margin:8px 0 26px;max-width:820px;line-height:1.05'>nosotros te ayudamos a contarla<br>como si fuera una película 🎬</div>
  <div class='pasos-cierre'>
    <div><span class='fn'>01</span><b>diagnóstico</b><p>Revisamos tu cuenta y lo que hace único a tu negocio.</p></div>
    <div><span class='fn'>02</span><b>tu fórmula</b><p>Tus series, tus guiones y un calendario a tu medida.</p></div>
    <div><span class='fn'>03</span><b>producción</b><p>Grabamos y editamos contigo, o le enseñamos a tu equipo.</p></div>
  </div>
  <div class='cta'>escríbenos por mensaje directo</div>
  <div class='logo-card'><img src='img/logo.png'><span>contenido orgánico que no se siente planeado.</span></div>
  <div class='cierre-tubo'>{tubo(LIMA, 100, .6, 14, CHAR)}</div>
</section>""")

EMO = "'Noto Color Emoji'"
CSS = capcut.CSS + f"""
body{{font-family:'IT',{EMO}}} .mano{{font-family:'CV',{EMO}}}
.tabla-dif th{{color:#b9b6bd}} table.mes.tabla-dif td{{background:#24242b;color:#e9e6ea;font-size:24px;padding:16px 16px}} table.mes.tabla-dif td:first-child{{background:{LIMA};color:{CHAR}}}
table.mes.tabla-dif td:nth-child(2){{text-decoration:line-through;text-decoration-color:{MAG};color:#9c99a1}} table.mes.tabla-dif td:nth-child(3){{color:#fff;font-weight:800}}
.resumen{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:10px}} .resumen>div{{background:#fff;border:2px solid #ece6ec;border-radius:24px;padding:24px 26px}}
.resumen .fn{{font-weight:800;font-size:74px;line-height:.9;color:{MAG};letter-spacing:-.05em}} .resumen b{{display:block;font-size:36px;letter-spacing:-.03em;margin:8px 0 6px;line-height:1.02}} .resumen p{{font-family:'CV';font-weight:700;font-size:30px;color:#5E5E68}}
.resultado-org{{margin-top:24px;background:{LIMA};border-radius:40px;padding:20px 30px;text-align:center;font-weight:800;font-size:40px;letter-spacing:-.03em}}
.semana-t td{{font-size:23px}} .semana-t td:last-child{{font-weight:700;color:{DEEP}}}
.errores-l li{{font-size:26px}} .errores-l .box{{border-color:{MAG}}}
.ejs{{display:grid;gap:10px;margin-bottom:16px}}
.ej{{border-radius:18px;padding:16px 22px;display:flex;gap:16px;align-items:baseline}} .ej.oscuro{{background:#24242b}} .ej.claro{{background:#fff;border:2px solid #ece6ec}}
.ejl{{flex:none;width:190px;font-family:'CV';font-weight:700;font-size:30px;color:{MAG};line-height:1}} .ej p{{font-size:22px;line-height:1.28;font-weight:700}} .pasos2 p{{font-size:22px}} .porque{{font-size:25px;margin-bottom:14px}} .ej{{padding:12px 20px}} .ej.oscuro p{{color:#e9e6ea}}
"""

html = f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>el sistema de contenido orgánico · the formulab</title><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
open(os.path.join(AQUI, 'guia.html'), 'w').write(html)
print(len(P), 'páginas')
