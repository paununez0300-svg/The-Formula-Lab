# The Formula Lab · estilo de video

Todo lo necesario para editar los reels de **the formulab** (el laboratorio creativo de contenido orgánico de Pau) con el estilo aprobado: guía, referencias, código, logo, stickers y sonidos.

> Contenido orgánico que no se siente planeado: grabado con celular, la creatividad vive en la edición.

## Qué hay aquí

| Carpeta | Qué es |
|---|---|
| `.claude/skills/the-formula-lab/SKILL.md` | **La guía completa**: colores, tipografías, subtítulos, motion graphics, stickers, sonidos, limpieza de video, cortes, estructura y lo que Pau rechazó. Claude la usa automáticamente. |
| `.claude/skills/the-formula-lab/referencias/` | Hoja de cuadros del reel aprobado (`fl01-aprobado.jpg`) e `inspiracion.md` (el reel que eligió Pau y de dónde salen los sonidos). |
| `codigo/src/efectos.tsx` | Catálogo de 10 efectos (rompe el marco, órbita, celular con vida, gráfico que crece…) con los colores como props. |
| `codigo/src/movimiento.ts` | Las 3 animaciones permitidas (slideLeft, slideUp, fadeIn) con ease in-out y motion blur + zonas seguras por plataforma. **Obligatorio en todo reel nuevo** (criterios de animación en la skill). |
| `codigo/src/formulab/` | Composición de Remotion del reel 01 (`FL01.tsx`), identidad (`marca.ts`) y palabras con tiempos. |
| `codigo/scripts/` | `recortar_stickers.py` (recorte limpio con IA), `dientes.py` (blanqueado sutil solo en la boca), `sonidos_formulab.py` (obturador y sonidos sintetizados), filtros de limpieza de audio y color. |
| `marca/` | `logo.png` (fondo transparente), `brand-board.pdf`, `stickers-3d/` (cromo y vidrio) y `stickers/` (paquete nuevo). |
| `sonidos/sfx-ref/` | Teclas, clics y destellos sacados del reel de referencia (Pau pidió usarlos tal cual). |
| `sonidos/sintetizados/` | Obturador, mouse, tecleo y ping hechos desde cero con numpy. |
| `storyboard/index.html` | Plantilla del panel de aprobación con los colores de the formulab. |

## Cómo se usa

El editor vive en el repo **PauTheCreative** (`editor-video/`, Remotion + FFmpeg + whisper.cpp) con la skill `editor-reels`, que tiene el proceso: transcribir, cortar, render de vista previa, panel de aprobación y exportar.

1. `bash editor-video/scripts/instalar.sh` en PauTheCreative.
2. Copia `codigo/src/formulab/` a `editor-video/src/formulab/`, `marca/` y `sonidos/` a `editor-video/public/formulab/` (`img/` = stickers-3d + logo, `stickers/`, `sfx-ref/`, `sfx/` = sintetizados) y agrega la `<Composition id="FL01">` en `src/Root.tsx`.
3. Para un reel nuevo copia `FL01.tsx` a `FL02.tsx` y sigue la guía de la skill.

## Paleta

`#EF18D6` magenta · `#C8F026` lima · `#19191E` charcoal · `#B0109F` magenta deep · `#FDE4FA` magenta tint · `#FAF7F9` paper · `#FFFFFF`

Tipografía: Inter Tight (sustituto libre de Helvetica Neue) en minúsculas + Caveat 700 como acento.

## Criterios de animación (obligatorios)

1. Solo `slideLeft`, `slideUp`, `fadeIn` (sin rebotes, giros ni temblores).
2. Ease in + ease out en todo.
3. Motion blur mientras algo se mueve.
4. Zonas seguras de la plataforma (Instagram: x 60–930, y 220–1500).
5. Identidad de la marca: fuentes, colores y lo que nunca se hace.

## Catálogo de 10 efectos (para que no se vea plano)

`efectos.tsx`: rompe el marco, la cámara atraviesa una palabra, letras de cristal 3D, órbita, interfaces flotantes, muro de titulares, celular con vida, gráfico que crece, garabatos vivos y zoom digital. Uno por sección (5–8 en un reel de 30 s), detrás de la persona y con los criterios de animación. Detalle en la skill.

## Catálogo 2: efectos de journal + emojis

`efectos.tsx` (11–20): sticker que aparece, polaroid, letra a mano, resaltador, notas del celular, chat, moodboard, portada de revista, planner, fotos desplegadas e índice. Emojis en textos en pantalla, uno por frase. Detalle en la skill.
