# The Formula Lab · estilo de video

Todo lo necesario para editar los reels de **the formulab** (el laboratorio creativo de contenido orgánico de Pau) con el estilo aprobado: guía, referencias, código, logo, stickers y sonidos.

> Contenido orgánico que no se siente planeado: grabado con celular, la creatividad vive en la edición.

## Qué hay aquí

| Carpeta | Qué es |
|---|---|
| `.claude/skills/the-formula-lab/SKILL.md` | **La guía completa**: colores, tipografías, subtítulos, motion graphics, stickers, sonidos, limpieza de video, cortes, estructura y lo que Pau rechazó. Claude la usa automáticamente. |
| `.claude/skills/the-formula-lab/referencias/` | Hoja de cuadros del reel aprobado (`fl01-aprobado.jpg`) e `inspiracion.md` (el reel que eligió Pau y de dónde salen los sonidos). |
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
