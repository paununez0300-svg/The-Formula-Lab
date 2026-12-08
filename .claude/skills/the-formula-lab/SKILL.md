---
name: the-formula-lab
description: Estilo de edición de los reels de The Formula Lab / the formulab (cuenta propia del laboratorio creativo de Pau): magenta, lima y charcoal; grotesca pesada en minúsculas + una palabra por frase en Caveat; textos que se escriben letra por letra con sonido de tecla real, palabras y chips que entran con clic, tubo de ensayo que se llena por paso, stickers del brand kit usados muy poco y solo cuando dicen algo; video limpio (audio sin ruido, color neutro, dientes blancos sutiles). Úsalo siempre que Pau pida un video, reel, storyboard o cambio para The Formula Lab, the formulab o "The Formula", junto con editor-reels (repo PauTheCreative) para el proceso técnico.
---

# Reels de The Formula Lab (the formulab)

the formulab es el laboratorio creativo de Pau (contenido orgánico para restaurantes y marcas personales). Su cuenta es la prueba de lo que venden: **grabado con celular, sin superproducción**, y la creatividad vive en la edición.

- **Nunca uses el brand kit personal de Pau** (rosa, vino, matcha, Fraunces, Caveat Brush) ni el look de Mau Fuentes (azul, Montserrat al pecho) o de Yamamoto (rojo, serif clásica). Este estilo es otro.
- Para el proceso técnico (instalar, transcribir, cortar pausas, render, panel de aprobación, entrega) sigue la skill `editor-reels` del repo **PauTheCreative** (`editor-video/`). Esta skill define **cómo se ve, se mueve y suena** un reel de the formulab.
- Si está disponible la skill `edicion-video-formulab` (identidad de la cuenta), es compatible con esta. Aquí está lo que Pau **aprobó en video**, y eso manda.

## Ejemplo aprobado

- **Reel 01 · "tu plan de contenido en 90 segundos"** (56 s, hablado a cámara, 3 tipos de contenido para restaurantes + CTA "comenta PLAN").
  - Código: `codigo/src/formulab/FL01.tsx` + `marca.ts` + `fl01-palabras.json`. En PauTheCreative vive en `editor-video/src/formulab/` (composición `FL01` en `src/Root.tsx`). Es la base: copia a `FL02.tsx` y cambia datos y tiempos.
  - Cuadros del video aprobado: `referencias/fl01-aprobado.jpg`. **Míralo con Read antes de empezar.**
  - Panel de aprobación (storyboard): `storyboard/index.html` (colección `formulab_fl01_v3`).
- **Inspiración que eligió Pau:** un reel de una creadora de "ChatGPT como estratega de contenido" (`referencias/inspiracion.md`). De ahí salieron el ritmo, los textos que se escriben con teclado, las palabras que aparecen con clic y **los sonidos** (Pau pidió usarlos tal cual). Nunca metas imagen ni voz de otra creadora en el video.

## Colores (solo estos, sin degradados ni multicolor)

| Token | Hex | Uso en video |
|---|---|---|
| magenta | `#EF18D6` | protagonista: palabra clave en Caveat, tachones, líquido del tubo, botón de enviar, etiqueta "EL ERROR" |
| lima | `#C8F026` | acento en dosis chicas: pastillas "FÓRMULA N.º 0X", "COMENTA", resumen, palabras en Caveat sobre fondo oscuro |
| charcoal | `#19191E` | tarjetas de texto y chips; texto sobre magenta o lima |
| magenta deep | `#B0109F` | texto chico ("¡enviado!") |
| magenta tint | `#FDE4FA` | chips claros (datos: "tu equipo", "el proceso") |
| paper | `#FAF7F9` | fondo del cierre con logo |
| blanco | `#FFFFFF` | texto sobre charcoal y subtítulos |

Magenta manda; la lima nunca ocupa más que el magenta en el mismo cuadro.

## Tipografía

- **Grotesca: Inter Tight** (`@fontsource/inter-tight` 300/400/700/800), sustituto libre de Helvetica Neue (la del logo). Siempre en **minúsculas**, apretada (`letter-spacing` −1 a −3 px). Etiquetas en MAYÚSCULAS chicas con tracking 4 px.
- **Caveat 700** (`@fontsource/caveat`): el "condimento". **Una palabra o frase corta por frase**, 20–30 % más grande que la base, rotada −3/−4°, en magenta (o lima sobre oscuro). Nunca párrafos.
- Juego de pesos en el subtítulo: palabras de relleno (≤3 letras) en 400 y más chicas; el resto en 800.

## Subtítulos

- **Una palabra a la vez a la altura del pecho** (`top` ≈ 1318), centrada, blanca, sin contorno, con sombra suave en 3 capas (se lee sobre la playera de rayas).
- Las palabras de `CLAVES` cambian a Caveat magenta/lima con rebote (ej.: antoja, close-up, scroll, proceso, confianza, reservar, mesas, plan).

## Narrativa: piensa como director de cine (regla de Pau para TODOS los videos de TODAS las marcas)

Todo guion, video, carrusel o caption se cuenta como una película, no como una lista. Pau rechazó lo literal: nunca anuncies la estructura ("te cuento un chisme", "lo mejor viene al final", "quédate hasta el final", "y ahora sí").
1. **Arranca en medio de la historia** (in medias res): una escena concreta con tensión desde el cuadro 0. Si no hay personaje real, el protagonista es quien ve ("llevas dos años pagándole a una agencia…"). Nunca inventes casos reales.
2. **Sube la tensión con conectores**, no con secciones: "y eso que…", "pero…", "así que…", "y ahí…", "hasta que…", "porque…". Cada escena complica la anterior.
3. **El tema se revela tarde**, como el título de una película, cuando ya se entendió por qué importa ("por eso las agencias de marketing se están muriendo").
4. **El valor llega en el clímax** (el sistema, la tabla, los pasos) y **cierra con un eco del inicio** (si empezó en "dejas de pagar y todo se apaga", termina en "cada video sigue trabajando aunque dejes de pagar").
5. **CTA** corto, después del clímax.
6. En pantalla, sin etiquetas que expliquen la estructura ("EL PROBLEMA", "POR QUÉ SE MUEREN"): la imagen cuenta la escena.

**Plantilla del formato (probada en el reel 05 de the formulab, que Pau aprobó: "¡qué diferencia!"):**

| Momento | Qué pasa | Ejemplo (reel 05) |
|---|---|---|
| 1 · escena fría | en medio de la acción, con tensión desde el cuadro 0 | "llevas 2 años pagándole a una agencia" + cobros que se apilan |
| 2 · el golpe | la consecuencia que duele | "y el mes que dejas de pagar…" → 0 mensajes |
| 3 · y eso que… | contexto que contradice el golpe | "al principio todo se veía bien" |
| 4 · pero… | la complicación | el chat: impresiones, no clientes |
| 5 · así que… | la decisión y su efecto | "dejas de pagar… y todo se apaga 📉" |
| 6 · y ahí… | la revelación incómoda | "nadie conoció a la persona detrás del logo" |
| 7 · porque… | la verdad de fondo | "la gente le compra a personas" |
| 8 · el título | el tema, tarde, como película | "por eso las agencias se están muriendo 🪦" |
| 9 · clímax con valor | lo que se guarda: pasos, tabla, sistema | agencia ❌ vs orgánico ✅ + sistema en 4 pasos |
| 10 · eco | cierra la herida del inicio | "y cada video sigue trabajando aunque dejes de pagar" |
| 11 · CTA | una sola acción | "guárdalo 📌 y comenta ORGÁNICO" |

Aplica igual para un restaurante (Yamamoto, Magnolia: la escena fría es una mesa, un platillo, una noche), un experto (Mau Fuentes: un cliente, un error, un número) o un teaser (la escena fría es el misterio y el "título" es la revelación). El guion de voz en off sigue los mismos conectores.

## Criterios de animación: que no parezca editado con IA (obligatorio en TODOS los videos)

Pau los adoptó de una referencia (reel "5 criterios que le debes dar a Claude para que tus videos no parezcan editados con IA", nov 2026). Mandan sobre cualquier animación anterior de esta skill.

1. **No sobreanimar: solo tres animaciones.** `slideLeft`, `slideUp` y `fadeIn` (y su salida). Nada de rebotes (`spring` con rebote), giros, temblores, escalas que se pasan ni elementos que se mecen. Si una animación no es una de las tres, no va.
2. **Ease in + ease out en todo.** Todo arranca y frena suave con la misma curva (`EASE` = bezier 0.42, 0, 0.58, 1), ~0.45 s por entrada o salida. Nunca movimiento lineal ni cortes de golpe en gráficos.
3. **Motion blur siempre.** Mientras algo se mueve lleva desenfoque proporcional a su velocidad; en reposo, cero. Ya viene en `slideLeft`/`slideUp` de `editor-video/src/movimiento.ts`.
4. **Zonas seguras de la plataforma.** Pregunta o confirma para qué red es el video. Nada de texto ni gráficos en la interfaz: Instagram Reels deja libre `x 60–930, y 220–1500` (sin la barra de arriba, los botones de la derecha ni el caption de abajo); TikTok y Shorts en `ZONA_SEGURA`. Revisa cada gráfico con `dentroDeZona()` antes del render.
5. **Identidad.** Usa solo las fuentes, colores y reglas de la marca (su skill) y respeta su lista de "lo que nunca debe hacer".

**En código:** `import {slideLeft, slideUp, fadeIn, EASE, ZONA_SEGURA, dentroDeZona} from '../movimiento';` → `style={slideUp(frame, t0, {salida: hasta})}`. El texto que se escribe letra por letra (con tecla) sigue permitido, porque no es animación de movimiento; cada palabra que aparece puede entrar con `fadeIn`.

**Velocidad (Pau, dic 2026):** las apariciones de 0.45 s se sienten lentas. En textos, tarjetas, burbujas y pendientes usa `POP` (`{dur: 0.2, distancia: 28}` de `movimiento.ts`): rápido como un pop pero sin rebote. Los dibujos (garabato, resaltador, palomita) van en 0.25–0.3 s.

## Catálogo de 10 efectos para que el video no se vea plano (obligatorio pensarlo en TODOS los videos)

Referencia de Pau (reel DfDOvols8DU, nov 2026). Código listo en `editor-video/src/efectos.tsx` (copia en `codigo/` de cada repo de marca). Cada reel nuevo usa **un efecto por sección del guion** (en un reel de 30 s salen 5–8), cada uno donde ilustre lo que se dice y nunca dos a la vez y siempre con los colores/fuentes de la marca:

| # | Efecto | Componente | Cuándo usarlo |
|---|---|---|---|
| 1 | **Rompe el marco**: el video se encoge en una tarjeta y la persona se sale por arriba | `rompeMarco()` + `MarcoTarjeta` | presentar un sistema, un "antes/después", una idea clave |
| 2 | **La cámara atraviesa una palabra** gigante | `Atraviesa` | transición entre secciones (no más de 1 por video) |
| 3 | **Letras de cristal 3D** detrás de la persona | `LetrasCristal` | palabra del CTA, nombre de la serie, número grande |
| 4 | **Órbita**: elementos que giran alrededor y pasan por detrás | `Orbita` (dos capas: `atras` antes de la persona, `frente` después) | listas cortas (3–5 piezas de un sistema) |
| 5 | **Interfaces flotantes** a un lado | `InterfazFlotante` | métricas, notificaciones, resultados |
| 6 | **Muro de titulares** detrás | `MuroTitulares` | reglas, misión, puntos que se acumulan |
| 7 | **Celular con vida** (perfil + feed que se mueve) | `CelularVivo` | hablar de una cuenta, un perfil, una app |
| 8 | **Gráfico que crece** | `GraficoCrece` | números y crecimiento. Solo datos reales; lo que no se sabe va como "?" |
| 9 | **Garabatos vivos** que se dibujan solos | `Garabato` | subrayar, encerrar, tachar o señalar algo que se dice |
| 10 | **Zoom digital** con esquinas de cámara y "×1.3" | `zoomDigital()` + `MarcoCamara` | remate o frase corta ("eso es todo") |

Cómo se combinan con los criterios de animación: las entradas y salidas siguen siendo solo slideLeft / slideUp / fadeIn con `EASE` y motion blur; los movimientos propios del efecto (órbita, scroll del celular, barras, trazos, zoom) también van con `EASE`, lentos y sin rebotes. Todo lo que no sea subtítulo va **detrás de la persona** (capa recortada con `persona.py`) salvo la mitad frontal de la órbita, y dentro de `ZONA_SEGURA`. Los subtítulos siguen palabra por palabra y limpios encima de todo. Antes de exportar, el panel de aprobación lista qué efecto va en cada sección.

## Catálogo 2: 10 efectos "de journal" + emojis

Referencia de Pau (reel DgiSOp3JCCJ, dic 2026). Mismo archivo `src/efectos.tsx`, componentes 11–20. Se combinan con el catálogo 1 bajo la misma regla: **un efecto por sección**, solo si ilustra lo que se dice, con los criterios de animación (nada rebota ni gira: las inclinaciones son fijas) y los colores/fuentes de la marca.

| # | Efecto | Componente | Cuándo usarlo |
|---|---|---|---|
| 11 | **Sticker que aparece** cuando lo nombras | `StickerAparece` (imagen o emoji) | objetos o ideas concretas; detrás de la persona |
| 12 | **Polaroid**: el video dentro de un marco polaroid con pie a mano | `rompeMarco()` + `Polaroid` | un momento personal, un "antes", un recuerdo |
| 13 | **Letra a mano** que se escribe sola | `LetraMano` | una frase íntima o de journal (en la fuente "a mano" de la marca) |
| 14 | **Resaltador** detrás de la palabra mientras se dice | `Resaltador` | la palabra clave de una frase o de un subtítulo |
| 15 | **Notas del celular** que se teclean | `NotaIphone` | ideas, listas rápidas, "apúntalo" |
| 16 | **Chat** de WhatsApp/iMessage que va llegando | `Chat` | conversaciones con clientes, objeciones, preguntas frecuentes |
| 17 | **Moodboard** tipo Pinterest | `Moodboard` | inspiración, estética, referencias |
| 18 | **Portada de revista** detrás de la persona | `PortadaRevista` | presentaciones, "edición especial", resultados |
| 19 | **Planner** con pendientes que se palomean | `Planner` | pasos, procesos, rutinas, la semana de contenido |
| 20 | **Fotos desplegadas** detrás | `FotosDetras` | trabajos, clientes, resultados (solo fotos reales y con permiso) |
| + | **Índice** del video arriba con el punto actual resaltado | `Indice` | listas de varios puntos: ayuda a quedarse y a guardar |

**Emojis (pedido de Pau):** úsalos en textos en pantalla, chats, notas y planners. Máximo uno por frase, al final, y que diga algo (📉 caída, 💸 dinero, ✅/❌ comparar, 📌 guárdalo). Se renderizan con Noto Color Emoji (`EMOJI` en `efectos.tsx`, ponlo al final de la pila de fuentes). En subtítulos palabra por palabra, no.

## Motion graphics (todo sale del brand kit)

> Desde los criterios de animación (arriba): los elementos se conservan como **vocabulario visual**, pero ya no entran con rebote, giro ni temblor. Todo entra y sale con `slideLeft`, `slideUp` o `fadeIn` con ease y motion blur. Las descripciones de "rebote", "cae de golpe", "se mece" o "tiembla" de los reels 01–03 quedan como historial, no como regla.

- **Tarjeta charcoal que se escribe letra por letra con cursor `|`** (Inter Tight 800, ~80–92 px): el título del gancho y el de cada paso. Cada letra = un sonido de tecla.
- **Pastilla lima "FÓRMULA N.º 0X"** que cae con rebote encima de la tarjeta al empezar cada punto (no "01 · …" de capítulo: es etiqueta de laboratorio).
- **Chips que entran con clic** en la palabra que los nombra, regados arriba de la cabeza (y ≈ 300–560), ligeramente rotados. Charcoal, tint o lima.
- **Tachón magenta**: una barra continua de 8 px que se extiende de izquierda a derecha (`scaleX`), cruzando la palabra por el centro, y el texto se apaga un poco. (Pau rechazó el tachón con SVG que salía en pedacitos.)
- **Notas a mano en Caveat** que se escriben solas (revelado con `clipPath`), con flecha opcional que se dibuja.
- **Tubo de ensayo** (trazo blanco del logo, líquido magenta con ola) a la derecha que se llena 1/3 → 2/3 → 3/3 con cada fórmula.
- **DM que llega** ("¿tienen mesa para hoy?") cuando se habla de que te escriban.
- **CTA**: pastilla "COMENTA" + caja de comentario blanca donde se escribe la palabra (tecla por letra), cursor cromado que da clic en el botón magenta de enviar → "¡enviado!" + "te mando el plan *escrito*", y sello giratorio "CONTENIDO ORGÁNICO · THE FORMULAB".
- **Burbujas** (círculos magenta/lima/blanco, relleno o contorno) solo en el gancho y en el cierre.
- **Cierre (2 s)**: fondo paper, logo con rebote (nunca recoloreado ni animado letra por letra) y "contenido que no se siente planeado" en Caveat magenta.
- Máximo dos elementos animados a la vez; nunca encima de la cara ni del subtítulo.

## Stickers (Pau: "muy esporádicamente e intelectualmente")

- **Máximo 2–3 por reel, y solo si dicen algo literal o son un chiste** con lo que se está diciendo. Nunca de adorno.
- En FL01 quedaron: **cursor cromado que hace scroll** en "detiene el scroll" y **cursor que da clic en enviar** en el CTA.
- **Rechazados en FL01**: botón "Start" en "para empezar" ("no viene al caso"); también se quitaron destello, reloj, exclamación, lupa, molécula y burbujas 3D por exceso.
- Archivos (fondo transparente, sin halos ni huecos blancos):
  - `marca/stickers-3d/`: cromo y vidrio del brand board (adn, átomo, burbuja, carpeta, cerebro, cursor, exclamación, lupa con lente de vidrio, molécula).
  - `marca/stickers/`: audífonos, mano, papel roto (marco con hueco transparente), ticket arrugado, tecla "End", botón "Start", herramientas de Paint, cámara (marco con pantalla transparente), destello cromado, estrellas rosas (grupo y 7 piezas), y del collage halftone: megáfono con mano, globos de chat, foco, ojo, explosión, boca con megáfono, exclamación de papel, reloj, rayo, mano con cámara, globo amarillo.
- Para recortar nuevos: `codigo/scripts/recortar_stickers.py` (rembg isnet + limpieza de borde; `--modo plano` para gráficos/pixel art; `--separar` para hojas con varios; `--rellenar` para vidrio/burbujas). Revisa siempre la hoja sobre charcoal **y** sobre magenta antes de usarlos.

## Sonidos (Pau: "cópialos tal cual" del reel de referencia)

En `sonidos/sfx-ref/`, separados de la voz con Demucs (`htdemucs`) y recortados uno por uno:
- `tecla-01…10`: teclas reales; **una por letra** que se escribe (rotando, volumen 0.3–0.45, 55 ms por letra).
- `clic-palabra-1…3`: el "tock" (~820 Hz) cuando entra una palabra, chip, nota, etiqueta o nivel del tubo.
- `clic-icono-1…3`: clic de mouse (cursor que hace scroll, enviar).
- `brillo-titulo`: destello al primer cuadro y en el cierre. `ping-foto`: el DM. `brillo-pin`, `destello-2027`, `tecleo-1/2`: extras.
- `sonidos/sintetizados/obturador.wav` (hecho con numpy) para el "clic de cámara" del close-up, con flash blanco y acercamiento fuerte.
- Voz siempre por encima; master a −14 LUFS con limitador (`final.sh`).

## Limpieza del video (pedida por Pau: "profesional y limpio, muy sutil")

- **Audio**: `highpass=f=85,lowpass=f=15000,afftdn=nr=12:nf=-50:tn=1,agate=threshold=0.012:ratio=1.6:attack=8:release=250,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3500:t=q:w=1.5:g=2,deesser=i=0.25,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=9`
- **Color neutro, nunca amarillo** (Pau rechazó el tono cálido; su cuarto ya sale amarillento): `hqdn3d=1.5:1.5:3:3,colorbalance=rm=-0.02:gm=-0.005:bm=0.05:rh=-0.03:gh=-0.01:bh=0.05,curves=master='0/0 0.25/0.28 0.5/0.53 0.8/0.83 1/1',eq=contrast=1.04:saturation=1.04:gamma=1.03,unsharp=5:5:0.35:5:5:0`. Mide la pared: debe quedar casi gris (R≈G≈B).
- **Dientes** más blancos, sutil y solo dentro de la boca: `codigo/scripts/dientes.py base.mp4 salida.mp4 --fuerza 0.85 --luz 12` (MediaPipe Face Landmarker; modelo en `~/video-tools/modelos/face_landmarker.task`; necesita `libegl1 libgles2`). Prueba primero con `--prueba 2,27,44` y mira el antes/después.

## Cortes (Pau: "que no se vea cuando empiezo o termino de grabar, sin cortar palabras")

- Pau graba **varios clips** (uno por bloque) y a veces repite el gancho: elige la mejor toma (sin trabarse) y descarta las otras.
- Recorta **cada clip por separado** antes de unir: `silencedetect=noise=-38dB:d=0.12`, confirma con whisper sobre el pedacito (whisper inventa frases en silencio, p. ej. "¡Suscríbete…"), y deja ~0.08 s antes de la primera palabra y ~0.1 s después de la última. Revisa los cuadros de cada borde (que no esté estirando la mano al celular).
- Luego `corte_base.py` solo con las pausas internas ≥ 0.35 s.
- Si cambias el corte después de animar, remapea todos los tiempos con las palabras como anclas (difflib entre transcripciones viejas y nuevas) en vez de rehacerlos a mano.

## Estructura (reel educativo hablado a cámara)

1. **Gancho (0–4.5 s)**: pastilla lima de a quién va ("PARA RESTAURANTES") + tarjeta que se escribe con la promesa + remate en Caveat magenta.
2. **Retención**: "ojo con el n.º 3" (tarjeta que se escribe) + nota "quédate hasta el final" con flecha.
3. **El error**: etiqueta magenta + chips de lo que hacen mal → tachones → la frase buena en Caveat.
4. **Fórmulas 01–03**: pastilla lima + tarjeta que se escribe con la palabra clave en Caveat + chips/nota + tubo que se llena.
5. **En pocas palabras**: resumen en 3 pastillas lima + lo que dejan atrás tachado + beneficio en Caveat.
6. **CTA**: comenta la palabra → caja de comentario + enviar + sello.
7. **Cierre** con logo (2 s).

Acercamientos por frase (jump cuts) alternando 1.0 / 1.12–1.14, con empujoncito de 4 cuadros; 1.28 con flash en el close-up.

## Portada y entrega

- Portada: cuadro del gancho con la tarjeta completa y la nota en Caveat, **sin subtítulo ni cursor**: `npx remotion still src/index.ts FL01 out/portada.png --frame=129 --props='{"portada":true}'`.
- Final a `pendientes/` (git lo ignora) + caption en la voz de la marca: cercano, de tú, sin prometer métricas ni sonar a agencia, cerrando con el CTA del video.

## Cada reel se ve distinto (Pau, reel 02: "siento que es igual al video anterior")

- La marca se queda (colores, Inter Tight + Caveat, teclas y clics de la referencia, limpieza, cierre con logo), pero **los elementos y animaciones se diseñan de nuevo para cada guion**. No copies tarjetas, tubo grande ni chips del reel anterior.
- Reel 02 (`FL02.tsx`, "tu contenido se siente anuncio"): gancho disfrazado de anuncio (barra "Patrocinado" + botón "Comprar ahora") y sello ANUNCIO que cae; títulos sobre franja de marcatexto lima que crece con las letras + número gigante en contorno; promos que caen y se desploman con gravedad; globo que se desinfla; switch "yo → tu cliente"; tarjetas "le duele → lo resuelves"; barra de reproductor con volumen a cero; swipe de todo el video en "se van"; teclas de teclado que caen en el CTA; gradilla de 3 tubitos.

## Subtítulos sencillos y stickers detrás de Pau (reel 02)

- **Subtítulo (reel 03, vigente)**: **palabra por palabra, una sola palabra a la vez** (Pau: las frases de 2–3 palabras se veían raras), blanca, Inter Tight 800 ~84 px (relleno ≤3 letras en 700 ~70 px), sombra firme, sin cajas ni rebotes. Antes (reel 02): frases de 2–3 palabras en blanco, Inter Tight 800 ~74 px, sombra firme en 3 capas, **sin cajas de color, sin rebotes y sin color en las palabras** (Pau: "no se leen, los efectos los saturan"; el magenta se pierde sobre la playera de rayas).
- **Stickers y gráficos van detrás de Pau**: `codigo/scripts/persona.py base.mp4 public/formulab/flXX-persona.webm` recorta su silueta (MediaPipe selfie_multiclass; modelo en `~/video-tools/modelos/selfie_multiclass.tflite`) y la exporta como WebM VP9 con alfa. En la composición: video → stickers/gráficos → `<OffthreadVideo transparent>` de la persona (con la misma transformación de zoom/swipe) → títulos, subtítulos y CTA al frente. Prueba primero con `--prueba 3,12,22` (recorte sobre magenta).

## Lo que Pau rechazó (no lo repitas)

- Color cálido / amarillento.
- Sonidos sintetizados "parecidos": quiere **los de la referencia**.
- Stickers de más o sin sentido (el "Start" en "para empezar").
- Stickers con fondos blancos, halos o huecos mal cortados.
- Tachones que no cruzan la palabra completa.
- Que se vea el inicio/fin de cada grabación o que se corten palabras.
- Dientes amarillos.
- Que un reel nuevo se vea igual al anterior.
- Subtítulos con cajas de color o efectos que compiten con los gráficos.
- Stickers encima de ella (siempre detrás de su silueta).
- Demasiados cortes muy rápidos (reel 03 v1 tenía 30+ en 34 s): máximo ~1 corte cada 2 s, sin ráfagas de cortes de menos de 1 s; barrido solo al abrir una sección.

## Sonidos en videos sin cara (reel 05)

Pau no quiso risers, engranes, flashes ni obturador en el explicativo. Lenguaje único: `sfx/pop-1..3` (pop corto sintetizado) en cada aparición, `sfx/burbuja` en el chat y `sfx/palomita` en el planner. Bajitos (0.3–0.45) porque va voz en off encima.
