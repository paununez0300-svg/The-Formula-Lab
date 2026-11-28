#!/usr/bin/env python3
"""Sonidos de The Formula Lab: clics, teclas, obturador y destellos.

Sintetizados desde cero con numpy (sin derechos de autor). Imitan el carácter
de los "soniditos" de UI de la referencia que eligió Pau: un clic corto con
tono (~820 Hz) cuando entra cada palabra o icono, tecleo mecánico cuando el
texto se escribe con cursor, clic de mouse, obturador de cámara y un brillo
agudo para el título.

Uso: python3 -I scripts/sonidos_formulab.py public/formulab/sfx
"""
import sys, os, wave
import numpy as np

SR = 44100
rng = np.random.default_rng(7)


def t(d):
    return np.arange(int(SR * d)) / SR


def env(d, ataque=0.001, caida=0.03):
    x = t(d)
    a = np.clip(x / max(ataque, 1e-4), 0, 1)
    return a * np.exp(-x / caida)


def ruido(d):
    return rng.standard_normal(int(SR * d))


def pasa_banda(x, lo, hi):
    f = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    f[(fr < lo) | (fr > hi)] = 0
    return np.fft.irfft(f, len(x))


def mezcla(largo, *partes):
    out = np.zeros(int(SR * largo))
    for inicio, s in partes:
        i = int(SR * inicio)
        n = min(len(s), len(out) - i)
        out[i:i + n] += s[:n]
    return out


def guardar(ruta, x, pico=0.85):
    x = x / (np.abs(x).max() + 1e-9) * pico
    fade = min(len(x), int(SR * 0.004))
    x[-fade:] *= np.linspace(1, 0, fade)
    with wave.open(ruta, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def tecla(tono=1.0):
    """Una tecla mecánica: golpe de ruido agudo + cuerpo grave corto."""
    d = 0.06
    golpe = pasa_banda(ruido(d), 2500 * tono, 9000) * env(d, 0.0003, 0.004)
    cuerpo = np.sin(2 * np.pi * 180 * tono * t(d)) * env(d, 0.0005, 0.012) * 0.6
    tic = pasa_banda(ruido(d), 900, 2500) * env(d, 0.0003, 0.008) * 0.5
    return golpe + cuerpo + tic


def clic_ui():
    """El 'tock' de la referencia: transiente + tono ~820 Hz con 2.4k/3.3k."""
    d = 0.09
    x = t(d)
    tono = (np.sin(2 * np.pi * 820 * x) + 0.35 * np.sin(2 * np.pi * 2460 * x)
            + 0.25 * np.sin(2 * np.pi * 3300 * x)) * env(d, 0.0008, 0.018)
    golpe = pasa_banda(ruido(d), 3000, 12000) * env(d, 0.0002, 0.002) * 0.6
    return tono + golpe


def mouse():
    """Clic de mouse: bajada y subida del botón (dos transientes cortos)."""
    def uno(brillo):
        d = 0.03
        return (pasa_banda(ruido(d), 1800 * brillo, 7000) * env(d, 0.0002, 0.0025)
                + np.sin(2 * np.pi * 1400 * brillo * t(d)) * env(d, 0.0003, 0.004) * 0.5)
    return mezcla(0.12, (0, uno(1.0)), (0.065, uno(1.25) * 0.55))


def obturador():
    """Obturador de cámara: clac de espejo + cortinilla + clac de cierre."""
    d = 0.08
    clac = lambda b: pasa_banda(ruido(d), 1200 * b, 8000) * env(d, 0.0003, 0.006)
    cort = pasa_banda(ruido(0.07), 3000, 11000) * np.hanning(int(SR * 0.07)) * 0.25
    return mezcla(0.28, (0, clac(1.0)), (0.035, cort), (0.12, clac(1.3) * 0.8))


def brillo():
    """Destello agudo para títulos: parciales 6.4k / 8k / 9.6k que se apagan."""
    d = 0.9
    x = t(d)
    s = np.zeros_like(x)
    for f, a, cd, ret in [(6400, 1.0, 0.25, 0), (8000, 0.8, 0.2, 0.04),
                          (9600, 0.7, 0.18, 0.08), (12800, 0.3, 0.1, 0.1)]:
        s += a * np.sin(2 * np.pi * f * x) * env(d, 0.002, cd) * (x >= ret)
    return s


def ping():
    """Notificación (aparece una foto/meme): dos tonos limpios 2.6k + 7.2k."""
    d = 0.7
    x = t(d)
    return (np.sin(2 * np.pi * 2620 * x) + 0.5 * np.sin(2 * np.pi * 7240 * x)) * env(d, 0.002, 0.16)


def tecleo(n_teclas, ritmo=0.075, seed=1):
    r = np.random.default_rng(seed)
    partes, pos = [], 0.0
    for i in range(n_teclas):
        partes.append((pos, tecla(r.uniform(0.85, 1.2)) * r.uniform(0.6, 1.0)))
        pos += ritmo * r.uniform(0.6, 1.4)
    return mezcla(pos + 0.08, *partes)


def main():
    dest = sys.argv[1] if len(sys.argv) > 1 else "public/formulab/sfx"
    os.makedirs(dest, exist_ok=True)
    guardar(f"{dest}/tecla.wav", tecla())
    guardar(f"{dest}/tecleo-corto.wav", tecleo(6, seed=2), 0.8)
    guardar(f"{dest}/tecleo.wav", tecleo(14, seed=3), 0.8)
    guardar(f"{dest}/tecleo-largo.wav", tecleo(26, seed=4), 0.8)
    guardar(f"{dest}/clic.wav", clic_ui())
    guardar(f"{dest}/mouse.wav", mouse())
    guardar(f"{dest}/obturador.wav", obturador())
    guardar(f"{dest}/brillo.wav", brillo(), 0.6)
    guardar(f"{dest}/ping.wav", ping(), 0.6)
    print("sonidos listos en", dest)


if __name__ == "__main__":
    main()
