# Inspiración que eligió Pau

Reel de Instagram (68 s, hablado a cámara, 5 tips numerados sobre ChatGPT como estratega de contenido):
https://www.instagram.com/reel/DgN0QSHxHSi/

Pau pidió: "así sean los videos de The Formula, pero con el estilo de The Formula", y usar **los mismos sonidos tal cual**.

## Lo que se tomó (ritmo y mecánica, no el look)

- Título al segundo 0: frase grande en sans + remate a mano + destello (sonido agudo).
- Subtítulo de una palabra a la altura del pecho.
- Cada punto: aparece el número y luego el texto **se escribe solo con cursor**, con **sonido de tecla por letra**.
- Listas: palabras regadas arriba de la cabeza que aparecen **una por una con un clic** ("tock" de ~30 ms con tono a ~820 Hz y armónicos a 2.4k/3.3k).
- Íconos que entran uno por uno con un clic más fuerte (tipo mouse).
- Una foto/meme chiquita que aparece con un ping (dos tonos limpios, 2.6k + 7.2k).

## Sonidos

Se separaron de la voz con Demucs (`python3 -m demucs -n htdemucs`, pista = drums + other + bass) y se recortaron en el ataque, con fundido de 3 ms al entrar y normalizados a −1 dBFS. Tiempos en el reel original:

| Archivo | Segundo |
|---|---|
| `brillo-titulo` | 0.05 |
| `ping-foto` | 11.28 |
| `tecla-01…10` | 12.61, 12.76, 13.24, 21.16, 21.64, 31.55, 32.40, 32.72, 39.96, 40.44 |
| `clic-palabra-1…3` | 16.93, 18.23, 20.13 |
| `brillo-pin` | 25.85 |
| `clic-icono-1…3` | 35.10, 35.77, 36.33 |
| `destello-2027` | 64.37 |
| `tecleo-1`, `tecleo-2` | 12.40, 31.50 (ráfagas completas) |

Lo más probable es que sean efectos de la biblioteca de CapCut/Instagram ("keyboard typing", "click"); si se necesitan en máxima calidad, búscalos ahí.

Nota: el modelo de Demucs se baja de `dl.fbaipublicfiles.com` (se agregó al entorno de la nube de Pau).
