#!/usr/bin/env python3
"""Recorta a la persona cuadro por cuadro y la exporta como video con transparencia (WebM VP9 con alfa).

Sirve para poner stickers y gráficos DETRÁS de quien habla (Pau: "que salgan atrás de mí,
no que me tapen"): en Remotion va el video normal, luego los gráficos, y encima este recorte.

Usa MediaPipe Image Segmenter (selfie_multiclass_256x256: pelo, cuerpo, cara, ropa).
Bordes suavizados y estabilizados en el tiempo para que no parpadeen.

Uso:
  python3 -I scripts/persona.py base.mp4 public/formulab/fl02-persona.webm
  python3 -I scripts/persona.py base.mp4 prueba.png --prueba 3,12,22   (ve el recorte sobre magenta)
Modelo: ~/video-tools/modelos/selfie_multiclass.tflite
"""
import argparse, os, subprocess
import numpy as np
import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

p = argparse.ArgumentParser()
p.add_argument("src"); p.add_argument("out")
p.add_argument("--prueba", default="")
p.add_argument("--suave", type=float, default=0.55, help="estabilidad en el tiempo (0 = nada, 0.8 = mucha)")
a = p.parse_args()

MODELO = os.path.expanduser("~/video-tools/modelos/selfie_multiclass.tflite")
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path=MODELO), running_mode=vision.RunningMode.VIDEO,
    output_confidence_masks=True, output_category_mask=False))

prev = None


def mascara(frame_bgr, ms):
    global prev
    h, w = frame_bgr.shape[:2]
    peq = cv2.resize(frame_bgr, (w // 2, h // 2))
    res = seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(peq, cv2.COLOR_BGR2RGB)), ms)
    fondo = res.confidence_masks[0].numpy_view()  # categoría 0 = fondo
    m = 1.0 - fondo
    m = cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR)
    # endurece un poco el borde y lo suaviza para que no se vea "nube"
    m = np.clip((m - 0.35) / 0.3, 0, 1)
    m = cv2.GaussianBlur(m, (0, 0), 1.6)
    if prev is not None:
        m = a.suave * prev + (1 - a.suave) * m
    prev = m
    return m


if a.prueba:
    cap = cv2.VideoCapture(a.src)
    tiras = []
    for k, s in enumerate(float(x) for x in a.prueba.split(",")):
        cap.set(cv2.CAP_PROP_POS_MSEC, s * 1000)
        ok, fr = cap.read()
        prev = None
        m = mascara(fr, int(s * 1000) + k)[..., None]
        mag = np.zeros_like(fr); mag[:] = (214, 24, 239)
        comp = (fr * m + mag * (1 - m)).astype(np.uint8)
        tiras.append(cv2.resize(comp, (360, 640)))
    cv2.imwrite(a.out, np.hstack(tiras)); print("prueba:", a.out); raise SystemExit

info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", a.src],
                      capture_output=True, text=True).stdout.strip().split(",")
w, h = int(info[0]), int(info[1]); num, den = map(int, info[2].split("/")); fps = num / den
lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
esc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}", "-r", info[2], "-i", "-",
                        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "6M", "-deadline", "realtime", "-cpu-used", "8", "-row-mt", "1", "-an", a.out], stdin=subprocess.PIPE)
n = 0
while True:
    buf = lee.stdout.read(w * h * 3)
    if len(buf) < w * h * 3:
        break
    fr = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
    m = mascara(fr, int(n * 1000 / fps))
    rgba = np.dstack([fr, (m * 255).astype(np.uint8)])
    esc.stdin.write(rgba.tobytes()); n += 1
esc.stdin.close(); esc.wait(); lee.wait()
print(n, "cuadros →", a.out)
