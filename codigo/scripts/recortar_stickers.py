#!/usr/bin/env python3
"""Recorta stickers con fondo transparente, sin halos ni huecos blancos.

- Fotos y objetos 3D: modelo de segmentación (rembg, isnet/birefnet) + limpieza de bordes.
- Gráficos planos o pixel art (fondo blanco liso): umbral por color, bordes duros.
- Hojas con varios stickers: separa cada pieza en su propio PNG (--separar).

Uso:
  python3 -I scripts/recortar_stickers.py foto.jpg salida/nombre [--modo ia|plano] [--separar] [--min 4000]
"""
import argparse, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

p = argparse.ArgumentParser()
p.add_argument("src"); p.add_argument("dest")
p.add_argument("--modo", default="ia", choices=["ia", "plano"])
p.add_argument("--separar", action="store_true")
p.add_argument("--min", type=int, default=4000, help="área mínima (px) de una pieza al separar")
p.add_argument("--modelo", default=os.environ.get("RECORTE_MODELO", "isnet-general-use"))
p.add_argument("--umbral", type=int, default=236)
p.add_argument("--rellenar", action="store_true", help="rellena huecos internos (burbujas, carpetas, vidrio)")
a = p.parse_args()

im = Image.open(a.src).convert("RGB")
rgb = np.array(im).astype(np.float32)

if a.modo == "ia":
    from rembg import remove, new_session
    out = remove(im, session=new_session(a.modelo), post_process_mask=True)
    alpha = np.array(out)[..., 3].astype(np.float32) / 255
else:
    # fondo = color claro conectado al borde (y huecos grandes del mismo color)
    claro = rgb.min(axis=2) > a.umbral
    lab, _ = ndimage.label(claro)
    borde = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fondo = np.isin(lab, list(borde))
    alpha = (~fondo).astype(np.float32)

# 1) quita motas sueltas y rellena agujeritos de 1-2 px dentro del objeto
duro = alpha > 0.5
duro = ndimage.binary_opening(duro, iterations=1)
lab, n = ndimage.label(duro)
if n:
    areas = ndimage.sum(duro, lab, range(1, n + 1))
    duro = np.isin(lab, [i + 1 for i, s in enumerate(areas) if s >= 300])
if a.rellenar:
    duro = ndimage.binary_fill_holes(duro)
    alpha = np.maximum(alpha, duro.astype(np.float32))
# 2) come 1 px de borde para matar el halo del fondo y suaviza
duro = ndimage.binary_erosion(duro, iterations=1)
suave = np.array(Image.fromarray((duro * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32) / 255
alpha = np.minimum(alpha, suave) if a.modo == "ia" else suave
# 3) descontamina el color del borde (resta el blanco que se mezcló)
borde = (alpha > 0.02) & (alpha < 0.98)
bg = 255.0
for c in range(3):
    ch = rgb[..., c]
    ch[borde] = np.clip((ch[borde] - bg * (1 - alpha[borde])) / np.maximum(alpha[borde], 0.05), 0, 255)
rgba = np.dstack([rgb, alpha * 255]).astype(np.uint8)
res = Image.fromarray(rgba, "RGBA")

os.makedirs(os.path.dirname(a.dest) or ".", exist_ok=True)
if not a.separar:
    res.crop(res.getbbox()).save(a.dest + ".png")
    print(a.dest + ".png", res.getbbox())
else:
    # agrupa piezas cercanas (p. ej. una estrella con su sombra) y guarda cada una
    m = ndimage.binary_dilation(alpha > 0.1, iterations=6)
    lab, n = ndimage.label(m)
    k = 0
    for sl, i in sorted(((s, i + 1) for i, s in enumerate(ndimage.find_objects(lab))), key=lambda x: (x[0][0].start // 150, x[0][1].start)):
        if (lab[sl] == i).sum() < a.min:
            continue
        k += 1
        pieza = rgba[sl].copy()
        pieza[..., 3] = np.where(lab[sl] == i, pieza[..., 3], 0)
        Image.fromarray(pieza, "RGBA").save(f"{a.dest}-{k:02d}.png")
    print(f"{k} piezas → {a.dest}-NN.png")
