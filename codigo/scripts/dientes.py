#!/usr/bin/env python3
"""Blanquea los dientes de forma sutil, solo dentro de la boca.

Detecta los labios cuadro por cuadro (MediaPipe Face Landmarker), arma una máscara
suave del interior de la boca y ahí, solo en los píxeles claros y poco rojos
(dientes, no lengua ni labios), quita lo amarillo y sube un poco la luz.
El resto del cuadro no se toca. El audio se copia tal cual.

Uso: python3 -I scripts/dientes.py entrada.mp4 salida.mp4 [--fuerza 0.6] [--prueba 12.5,30.2]
Modelo: ~/video-tools/modelos/face_landmarker.task
"""
import argparse, os, subprocess
import numpy as np
import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

p = argparse.ArgumentParser()
p.add_argument("src"); p.add_argument("out")
p.add_argument("--fuerza", type=float, default=0.6, help="0–1: cuánto amarillo se quita")
p.add_argument("--luz", type=float, default=7, help="cuánta luz sube (L de LAB, 0–255)")
p.add_argument("--prueba", default="", help="segundos separados por coma: guarda antes/después y no procesa el video")
a = p.parse_args()

MODELO = os.path.expanduser("~/video-tools/modelos/face_landmarker.task")
INTERIOR = [78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308, 324, 318, 402, 317, 14, 87, 178, 88, 95]

det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODELO), running_mode=vision.RunningMode.VIDEO, num_faces=1))


def procesa(frame_bgr, ms):
    h, w = frame_bgr.shape[:2]
    # detecta en un cuadro reducido (más rápido); las coordenadas son normalizadas
    peq = cv2.resize(frame_bgr, (w // 2, h // 2))
    res = det.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(peq, cv2.COLOR_BGR2RGB)), ms)
    if not res.face_landmarks:
        return frame_bgr, None
    lm = res.face_landmarks[0]
    pts = np.array([[lm[i].x * w, lm[i].y * h] for i in INTERIOR], np.int32)
    x0, y0 = np.maximum(pts.min(0) - 20, 0); x1, y1 = np.minimum(pts.max(0) + 20, [w - 1, h - 1])
    if x1 - x0 < 10 or y1 - y0 < 6:
        return frame_bgr, None  # boca cerrada
    roi = frame_bgr[y0:y1, x0:x1].astype(np.float32)
    m = np.zeros((y1 - y0, x1 - x0), np.uint8)
    cv2.fillPoly(m, [pts - [x0, y0]], 255)
    m = cv2.erode(m, np.ones((3, 3), np.uint8))
    m = cv2.GaussianBlur(m, (0, 0), 2.0).astype(np.float32) / 255
    lab = cv2.cvtColor(roi.astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)
    L, A, B = lab[..., 0], lab[..., 1] - 128, lab[..., 2] - 128
    # "dientes": claros, sin mucho rojo (A) — la lengua y la encía quedan fuera
    claro = np.clip((L - 105) / 45, 0, 1)
    poco_rojo = np.clip((22 - A) / 12, 0, 1)
    wgt = m * claro * poco_rojo
    lab[..., 2] = 128 + B * (1 - a.fuerza * wgt)          # menos amarillo
    lab[..., 1] = 128 + A * (1 - 0.35 * a.fuerza * wgt)   # un pelín menos rojo
    lab[..., 0] = np.clip(L + a.luz * wgt, 0, 255)        # un poco más de luz
    nuevo = cv2.cvtColor(lab.astype(np.uint8), cv2.COLOR_LAB2BGR)
    out = frame_bgr.copy()
    out[y0:y1, x0:x1] = nuevo
    return out, (x0, y0, x1, y1)


if a.prueba:
    cap = cv2.VideoCapture(a.src)
    fps = cap.get(cv2.CAP_PROP_FPS)
    tiras = []
    for k, s in enumerate(float(x) for x in a.prueba.split(",")):
        # el detector en modo video necesita tiempos crecientes
        cap.set(cv2.CAP_PROP_POS_MSEC, s * 1000)
        ok, f = cap.read()
        if not ok:
            continue
        g, box = procesa(f, int(s * 1000) + k)
        if box is None:
            print(s, "sin boca"); continue
        x0, y0, x1, y1 = box
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        c = lambda im: cv2.resize(im[max(cy - 110, 0):cy + 110, max(cx - 170, 0):cx + 170], (680, 440))
        tiras.append(np.hstack([c(f), c(g)]))
    cv2.imwrite(a.out, np.vstack(tiras))
    print("prueba:", a.out)
    raise SystemExit

info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                       "-of", "csv=p=0", a.src], capture_output=True, text=True).stdout.strip().split(",")
w, h = int(info[0]), int(info[1]); num, den = map(int, info[2].split("/")); fps = num / den
lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
escribe = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", info[2],
                            "-i", "-", "-i", a.src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
n = sin = 0
while True:
    buf = lee.stdout.read(w * h * 3)
    if len(buf) < w * h * 3:
        break
    f = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
    g, box = procesa(f, int(n * 1000 / fps))
    sin += box is None
    escribe.stdin.write(g.tobytes()); n += 1
escribe.stdin.close(); escribe.wait(); lee.wait()
print(f"{n} cuadros · boca no detectada/cerrada en {sin}")
