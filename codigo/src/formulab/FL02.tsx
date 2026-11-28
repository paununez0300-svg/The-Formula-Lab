import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import {FL, FF} from './marca';
import {Sello} from './FL01';
import words from './fl02-palabras.json';

// ============================================================================
// The Formula Lab · reel 02 · "tu contenido se siente anuncio por estas 3 cosas"
// Mismo ADN de marca que FL01 (colores, letras, teclas y clics de la referencia),
// pero OTROS elementos y animaciones (Pau: "siento que es igual al anterior"):
//   - gancho disfrazado de anuncio (barra "Patrocinado" + botón) y sello ANUNCIO
//   - títulos sobre franja de marcatexto lima + número gigante en contorno
//   - stickers de promo que caen y luego se desploman con gravedad
//   - globo que se desinfla, switch "yo → tu cliente", flecha dolor → solución
//   - barra de reproductor con volumen a cero + swipe del video en "se van"
//   - CTA con teclas de teclado que caen letra por letra
//   - subtítulo en frases de 2–3 palabras con la palabra activa en caja
//   - gradilla de 3 tubitos que se llenan (en vez del tubo grande)
// ============================================================================

type W = {t: number; e: number; w: string};
const FPS = 30;
export const FL02_VIDEO = 37.80;
export const FL02_CIERRE = 2.0;
export const FL02_TOTAL = FL02_VIDEO + FL02_CIERRE;

const f = (s: number) => Math.round(s * FPS);
const limpia = (w: string) => w.toLowerCase().replace(/[.,;:!?¡¿"…]/g, '');
const pop = (frame: number, delay = 0, damping = 11) => spring({frame: frame - delay, fps: FPS, config: {damping, mass: 0.55, stiffness: 170}});
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const sombra = '0 0 2px rgba(25,25,30,.55), 0 2px 6px rgba(25,25,30,.45), 0 6px 22px rgba(25,25,30,.45)';
const caja = '0 12px 34px rgba(25,25,30,.25)';
const fuera = (frame: number, hasta: number) => interpolate(frame, [f(hasta) - 4, f(hasta)], [1, 0], clamp);

// ---------------------------------------------------------------- datos ----
const BLOQUES: {t: number; z: number}[] = [
  {t: 0, z: 1}, {t: 2.60, z: 1.14}, {t: 6.34, z: 1}, {t: 8.50, z: 1.14}, {t: 12.72, z: 1}, {t: 15.68, z: 1.12},
  {t: 18.60, z: 1}, {t: 22.22, z: 1.14}, {t: 24.44, z: 1}, {t: 27.34, z: 1.14}, {t: 30.74, z: 1.22}, {t: 33.08, z: 1}, {t: 34.12, z: 1.12},
];
// palabra clave: caja magenta (las demás, caja lima mientras se dicen)
const CLAVES = new Set(['anuncio', 'ventas', 'vendiendo', 'vendan', 'ti', 'dolor', 'mejores', 'resuelves', 'pantalla', 'audio', 'van', 'nota', 'errores', 'funcionan']);

const ERRORES = [
  {t: 6.34, hasta: 15.66, num: '01', titulo: 'empiezas vendiendo'},
  {t: 15.68, hasta: 24.42, num: '02', titulo: 'hablas de ti'},
  {t: 24.44, hasta: 33.00, num: '03', titulo: 'sin texto en pantalla'},
];

const PROMOS = [
  {t: 9.24, text: '¡COMPRA YA!', x: 70, y: 560, r: -9, bg: FL.magenta, color: FL.blanco, tam: 54},
  {t: 9.64, text: '-20%', x: 790, y: 520, r: 12, bg: FL.lima, color: FL.charcoal, tam: 70, redondo: true},
  {t: 10.29, text: 'PROMO', x: 580, y: 690, r: -6, bg: FL.charcoal, color: FL.lima, tam: 56},
  {t: 11.97, text: 'DESCUENTOS', x: 40, y: 780, r: 7, bg: FL.tint, color: FL.deep, tam: 50},
];
const CAEN = 13.38; // "nadie se mete a Instagram…": se desploman

type Nota = {t: number; hasta: number; text: string; y: number; r: number; color: string; tam: number; flecha?: 'arriba'};
const NOTAS: Nota[] = [
  {t: 3.61, hasta: 5.30, text: 'casi nadie la nota', y: 520, r: -3, color: FL.lima, tam: 86},
  {t: 5.36, hasta: 6.30, text: 'y te está costando ventas', y: 520, r: -3, color: FL.magenta, tam: 80},
  {t: 14.59, hasta: 15.62, text: 'para que le vendan', y: 560, r: -4, color: FL.magenta, tam: 100},
  {t: 28.99, hasta: 30.20, text: 'por eso: subtítulos', y: 1440, r: -3, color: FL.lima, tam: 80, flecha: 'arriba'},
  {t: 31.62, hasta: 33.00, text: 'el que casi nadie nota', y: 560, r: -3, color: FL.lima, tam: 90},
];

const SWIPE = 30.28; // "se van": el video se va hacia arriba como un scroll

const FX: {t: number; src: string; v: number}[] = [
  {t: 0.0, src: 'brillo', v: 0.35},
  {t: 0.84, src: 'mouse', v: 0.85},
  {t: 19.52, src: 'clic', v: 0.5},
  {t: 21.22, src: 'clic', v: 0.45},
  {t: 21.55, src: 'clic', v: 0.45},
  {t: 21.85, src: 'mouse', v: 0.7},
  {t: 22.57, src: 'clic', v: 0.5},
  {t: 23.37, src: 'clic', v: 0.5},
  {t: 27.34, src: 'clic', v: 0.5},
  {t: 27.95, src: 'mouse', v: 0.7},
  {t: SWIPE, src: 'mouse', v: 0.7},
  {t: SWIPE + 0.3, src: 'mouse', v: 0.45},
  {t: 33.08, src: 'clic', v: 0.55},
  {t: 34.12, src: 'clic', v: 0.55},
  {t: 35.30, src: 'clic', v: 0.5},
  {t: FL02_VIDEO + 0.15, src: 'brillo', v: 0.35},
];

// --------------------------------------------------------------- piezas ----
const Portada = React.createContext(false);

const bloqueEn = (t: number) => { let b = BLOQUES[0]; for (const x of BLOQUES) if (t >= x.t) b = x; return b; };

// zoom por frase + swipe en "se van" (la persona recortada usa exactamente lo mismo)
const useMovimiento = () => {
  const frame = useCurrentFrame();
  const b = bloqueEn(frame / FPS);
  const local = frame - f(b.t);
  const z = b.z * interpolate(local, [0, 4], [1.025, 1], clamp);
  const sw = frame - f(SWIPE);
  const dy = sw < 0 ? 0 : interpolate(sw, [0, 5, 9, 16], [0, -460, -460, 0], clamp) + (sw > 16 ? Math.sin((sw - 16) / 2) * 10 * Math.max(0, 1 - (sw - 16) / 10) : 0);
  const blur = sw >= 0 && sw < 16 ? interpolate(sw, [0, 3, 12, 16], [0, 6, 6, 0], clamp) : 0;
  return {transform: `translateY(${dy}px) scale(${z})`, transformOrigin: '50% 45%', filter: blur ? `blur(${blur}px)` : undefined} as React.CSSProperties;
};

const Video: React.FC = () => (
  <AbsoluteFill style={useMovimiento()}>
    <OffthreadVideo src={staticFile('formulab/fl02-base.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
  </AbsoluteFill>
);

// Pau recortada (scripts/persona.py): va ENCIMA de los stickers y gráficos, para que salgan detrás de ella
const Persona: React.FC = () => (
  <AbsoluteFill style={useMovimiento()}>
    <OffthreadVideo src={staticFile('formulab/fl02-persona.webm')} transparent muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
  </AbsoluteFill>
);

// Subtítulo sencillo (Pau: "no se leen, los efectos los saturan"): frases cortas en blanco
// con sombra firme, la palabra clave en magenta; sin cajas, sin rebotes
const FRASES: W[][] = (() => {
  const out: W[][] = []; let g: W[] = [];
  (words as W[]).forEach((w, i, ws) => {
    g.push(w);
    const sig = ws[i + 1];
    const corta = /[.,;:!?]$/.test(w.w) || !sig || sig.t - w.e > 0.22 || g.length >= 3;
    if (corta) { out.push(g); g = []; }
  });
  return out;
})();

const Subtitulo: React.FC = () => {
  const frame = useCurrentFrame();
  if (React.useContext(Portada)) return null;
  const t = frame / FPS;
  const g = FRASES.find((fr, i) => t >= fr[0].t - 0.03 && (i + 1 >= FRASES.length ? t <= fr[fr.length - 1].e + 0.3 : t < FRASES[i + 1][0].t - 0.03));
  if (!g || t > FL02_VIDEO) return null;
  return (
    <div style={{position: 'absolute', top: 1310, width: '100%', textAlign: 'center', padding: '0 80px'}}>
      {g.map((w, k) => {
        if (t < w.t - 0.03) return null;
        const txt = limpia(w.w);
        return (
          <span key={k} style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 74, letterSpacing: -2.5, lineHeight: 1.15, marginRight: 18,
            color: FL.blanco, textShadow: '0 0 3px rgba(25,25,30,.85), 0 3px 10px rgba(25,25,30,.7), 0 8px 26px rgba(25,25,30,.5)'}}>{txt}</span>
        );
      })}
    </div>
  );
};

const Cursor: React.FC = () => {
  const frame = useCurrentFrame();
  if (React.useContext(Portada)) return null;
  return <span style={{opacity: Math.floor(frame / 8) % 2 === 0 ? 1 : 0, fontWeight: 300, marginLeft: 2}}>|</span>;
};
const letrasEn = (frame: number, t0: number, n: number, vel = 0.05) => Math.max(0, Math.min(n, Math.floor((frame - f(t0)) / (vel * FPS)) + 1));

// Título que se escribe sobre una franja de marcatexto lima que crece con las letras
const Marca: React.FC<{t: number; hasta: number; text: string; y: number; tam?: number}> = ({t, hasta, text, y, tam = 74}) => {
  const frame = useCurrentFrame();
  const n = letrasEn(frame, t, text.length);
  const ancho = interpolate(frame, [f(t) - 3, f(t) + Math.ceil(text.length * 0.05 * FPS)], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', top: y, width: '100%', display: 'flex', justifyContent: 'center', opacity: fuera(frame, hasta)}}>
      <div style={{position: 'relative', padding: '6px 26px 14px'}}>
        <div style={{position: 'absolute', inset: 0, background: FL.lima, borderRadius: 10, transform: `scaleX(${ancho}) rotate(-1.5deg)`, transformOrigin: 'left center'}} />
        <span style={{position: 'relative', fontFamily: FF.grotesca, fontWeight: 800, fontSize: tam, letterSpacing: -3, color: FL.charcoal, whiteSpace: 'nowrap'}}>
          {text.slice(0, n)}{n < text.length && <Cursor />}
        </span>
      </div>
    </div>
  );
};

// Número gigante en contorno + "error" a mano
const Numero: React.FC<{t: number; hasta: number; num: string}> = ({t, hasta, num}) => {
  const frame = useCurrentFrame();
  const s = pop(frame, f(t), 9);
  return (
    <div style={{position: 'absolute', left: 64, top: 120, opacity: fuera(frame, hasta), transform: `translateX(${(1 - s) * -80}px)`}}>
      <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 230, letterSpacing: -12, color: 'transparent', WebkitTextStroke: `5px ${FL.blanco}`, lineHeight: 1}}>{num}</span>
      <span style={{position: 'absolute', left: 250, top: 70, fontFamily: FF.mano, fontWeight: 700, fontSize: 92, color: FL.magenta, transform: `rotate(-6deg) scale(${pop(frame, f(t) + 6, 8)})`, display: 'inline-block', textShadow: sombra}}>error</span>
    </div>
  );
};

// Gradilla con 3 tubitos que se llenan, uno por error
const Gradilla: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(6.34) || frame > f(33.0)) return null;
  const s = pop(frame, f(6.34), 10);
  const tubito = (i: number) => {
    const lleno = spring({frame: frame - f(ERRORES[i].t + 0.2), fps: FPS, config: {damping: 10}});
    const h = 120 * lleno;
    return (
      <svg key={i} width={54} height={170} viewBox="0 0 54 170">
        <defs><clipPath id={`tb${i}`}><path d="M11 22 L11 140 Q11 160 27 160 Q43 160 43 140 L43 22 Z" /></clipPath></defs>
        <g clipPath={`url(#tb${i})`}><rect x={0} y={160 - h} width={54} height={h} fill={i === 1 ? FL.lima : FL.magenta} /></g>
        <path d="M11 22 L11 140 Q11 160 27 160 Q43 160 43 140 L43 22" stroke={FL.blanco} strokeWidth={5} fill="none" />
        <rect x={4} y={12} width={46} height={12} rx={6} stroke={FL.blanco} strokeWidth={5} fill="none" />
      </svg>
    );
  };
  return (
    <div style={{position: 'absolute', right: 60, top: 150, transform: `scale(${s})`, transformOrigin: 'top right', opacity: fuera(frame, 33.0)}}>
      <div style={{display: 'flex', gap: 6, filter: 'drop-shadow(0 6px 14px rgba(25,25,30,.35))'}}>{[0, 1, 2].map(tubito)}</div>
      <div style={{height: 10, background: FL.blanco, borderRadius: 6, marginTop: -6, boxShadow: '0 4px 10px rgba(25,25,30,.3)'}} />
    </div>
  );
};

// Gancho: barra de "Patrocinado" + botón "comprar ahora" (parodia de anuncio, sin marcas reales)
const Anuncio: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame > f(1.75)) return null;
  const s = pop(frame, 0, 12);
  const o = fuera(frame, 1.75);
  return (
    <>
      <div style={{position: 'absolute', left: 60, right: 60, top: 120, opacity: o, transform: `translateY(${(1 - s) * -60}px)`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 18, background: 'rgba(255,255,255,.95)', borderRadius: 28, padding: '16px 24px', boxShadow: caja}}>
          <div style={{width: 64, height: 64, borderRadius: '50%', background: FL.magenta}} />
          <div style={{display: 'flex', flexDirection: 'column'}}>
            <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 34, color: FL.charcoal, letterSpacing: -1}}>tu marca</span>
            <span style={{fontFamily: FF.grotesca, fontWeight: 400, fontSize: 26, color: FL.gris}}>Patrocinado</span>
          </div>
        </div>
      </div>
      <div style={{position: 'absolute', left: 60, right: 60, top: 1480, opacity: o, transform: `translateY(${(1 - s) * 60}px)`}}>
        <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: 'rgba(255,255,255,.95)', borderRadius: 24, padding: '22px 32px', boxShadow: caja}}>
          <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 38, color: FL.charcoal, letterSpacing: -1}}>Comprar ahora</span>
          <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 46, color: FL.charcoal}}>›</span>
        </div>
      </div>
    </>
  );
};

// Sello "ANUNCIO" que cae de golpe con temblor
const SelloAnuncio: React.FC = () => {
  const frame = useCurrentFrame();
  const t0 = f(0.84);
  if (frame < t0 || frame > f(2.6)) return null;
  const l = frame - t0;
  const esc = interpolate(l, [0, 5], [2.4, 1], {...clamp, easing: (x) => 1 - Math.pow(1 - x, 3)});
  const tiembla = l >= 5 && l < 11 ? Math.sin(l * 3) * (11 - l) * 1.6 : 0;
  return (
    <div style={{position: 'absolute', top: 430, width: '100%', display: 'flex', justifyContent: 'center', opacity: fuera(frame, 2.6)}}>
      <div style={{transform: `translate(${tiembla}px, ${tiembla * 0.6}px) rotate(-11deg) scale(${esc})`, border: `9px solid ${FL.magenta}`, borderRadius: 18, padding: '6px 34px 12px',
        fontFamily: FF.grotesca, fontWeight: 800, fontSize: 130, letterSpacing: 4, color: FL.magenta, background: 'rgba(255,255,255,.15)'}}>ANUNCIO</div>
    </div>
  );
};

// "estas tres cosas": 3 contadores; en "la tercera" se encierra el 3 con un círculo a mano
const Contadores: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(1.78) || frame > f(6.30)) return null;
  const marca = interpolate(frame, [f(2.70), f(2.70) + 10], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', top: 290, width: '100%', display: 'flex', justifyContent: 'center', gap: 34, opacity: fuera(frame, 6.30)}}>
      {[0, 1, 2].map((i) => {
        const s = pop(frame, f(1.78) + i * 4, 9);
        const apaga = i < 2 ? 1 - 0.6 * marca : 1;
        return (
          <div key={i} style={{position: 'relative', width: 150, height: 150, borderRadius: '50%', background: FL.charcoal, display: 'flex', alignItems: 'center', justifyContent: 'center',
            transform: `scale(${s})`, opacity: apaga, boxShadow: caja}}>
            <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 92, color: i === 2 ? FL.lima : FL.blanco, letterSpacing: -3}}>{i + 1}</span>
            {i === 2 && (
              <svg width={230} height={230} viewBox="0 0 230 230" style={{position: 'absolute', left: -40, top: -40, overflow: 'visible'}}>
                <path d="M120 18 C55 14 14 60 20 118 C26 178 90 214 150 200 C205 186 222 120 200 72 C182 34 140 16 96 26" stroke={FL.magenta} strokeWidth={10} fill="none" strokeLinecap="round"
                  pathLength={1} strokeDasharray={1} strokeDashoffset={1 - marca} />
              </svg>
            )}
          </div>
        );
      })}
    </div>
  );
};

// Stickers de promo: caen de golpe en su palabra y se desploman con gravedad en CAEN
const Promos: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(9.2) || frame > f(14.6)) return null;
  return (
    <>
      {PROMOS.map((p, i) => {
        if (frame < f(p.t)) return null;
        const l = frame - f(p.t);
        const esc = interpolate(l, [0, 4], [1.8, 1], {...clamp, easing: (x) => 1 - Math.pow(1 - x, 3)});
        const c = frame - f(CAEN + i * 0.1);
        const dy = c > 0 ? 3.2 * c * c : 0;
        const giro = c > 0 ? c * (i % 2 ? 4 : -4) : 0;
        return (
          <div key={i} style={{position: 'absolute', left: p.x, top: p.y, transform: `translateY(${dy}px) rotate(${p.r + giro}deg) scale(${esc})`,
            background: p.bg, color: p.color, fontFamily: FF.grotesca, fontWeight: 800, fontSize: p.tam, letterSpacing: -1,
            padding: p.redondo ? 0 : '14px 30px 18px', width: p.redondo ? 190 : undefined, height: p.redondo ? 190 : undefined, borderRadius: p.redondo ? '50%' : 18,
            display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: caja, border: p.bg === FL.charcoal ? `4px solid ${FL.lima}` : 'none'}}>{p.text}</div>
        );
      })}
    </>
  );
};

// Globo "somos los mejores" que se desinfla en "no le dice nada a nadie"
const Globo: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(19.52) || frame > f(21.65)) return null;
  const s = pop(frame, f(19.52), 9);
  const d = frame - f(21.22);
  const des = d > 0 ? interpolate(d, [0, 12], [1, 0], {...clamp, easing: (x) => x * x}) : 1;
  const bam = d > 0 && d < 12 ? Math.sin(d * 2.4) * 6 : 0;
  return (
    <div style={{position: 'absolute', left: 120, top: 520, transform: `scale(${s * des}) rotate(${-4 + bam}deg)`, transformOrigin: '20% 100%'}}>
      <div style={{background: FL.blanco, borderRadius: '44px 44px 44px 10px', padding: '22px 38px', boxShadow: caja, fontFamily: FF.grotesca, fontWeight: 800, fontSize: 58, letterSpacing: -2, color: FL.charcoal}}>
        somos los mejores
      </div>
    </div>
  );
};

// Switch "yo → tu cliente" y luego "le duele → lo resuelves"
const Switch: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(21.55) || frame > f(22.55)) return null;
  const s = pop(frame, f(21.55), 10);
  const k = interpolate(frame, [f(21.85), f(22.15)], [0, 1], {...clamp, easing: (x) => 1 - Math.pow(1 - x, 2)});
  return (
    <div style={{position: 'absolute', top: 520, width: '100%', display: 'flex', justifyContent: 'center', transform: `scale(${s})`, opacity: fuera(frame, 22.55)}}>
      <div style={{position: 'relative', width: 620, height: 120, borderRadius: 70, background: k > 0.5 ? FL.magenta : FL.charcoal, boxShadow: caja}}>
        <div style={{position: 'absolute', top: 12, left: 12 + k * 300, width: 296, height: 96, borderRadius: 50, background: FL.blanco}} />
        <span style={{position: 'absolute', left: 0, width: 320, top: 22, textAlign: 'center', fontFamily: FF.grotesca, fontWeight: 800, fontSize: 54, color: k > 0.5 ? FL.blanco : FL.charcoal, letterSpacing: -2}}>yo</span>
        <span style={{position: 'absolute', left: 300, width: 320, top: 22, textAlign: 'center', fontFamily: FF.grotesca, fontWeight: 800, fontSize: 54, color: k > 0.5 ? FL.charcoal : FL.blanco, letterSpacing: -2}}>tu cliente</span>
      </div>
    </div>
  );
};

const DolorSolucion: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(22.57) || frame > f(24.42)) return null;
  const a = pop(frame, f(22.57), 9), b = pop(frame, f(23.37), 9);
  const flecha = interpolate(frame, [f(23.0), f(23.4)], [0, 1], clamp);
  const tarjeta = (txt: string, bg: string, color: string, s: number, r: number) => (
    <div style={{transform: `scale(${s}) rotate(${r}deg)`, background: bg, color, borderRadius: 24, padding: '18px 30px 22px', fontFamily: FF.grotesca, fontWeight: 800, fontSize: 52, letterSpacing: -2, boxShadow: caja, whiteSpace: 'nowrap'}}>{txt}</div>
  );
  return (
    <div style={{position: 'absolute', top: 540, width: '100%', display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 18, opacity: fuera(frame, 24.42)}}>
      {tarjeta('le duele', FL.tint, FL.deep, a, -3)}
      <svg width={110} height={60} viewBox="0 0 110 60"><path d="M6 34 Q50 10 96 30 M96 30 L78 16 M96 30 L80 46" stroke={FL.blanco} strokeWidth={8} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - flecha} style={{filter: 'drop-shadow(0 2px 6px rgba(25,25,30,.5))'}} /></svg>
      {frame >= f(23.37) ? tarjeta('lo resuelves', FL.lima, FL.charcoal, b, 3) : <div style={{width: 330}} />}
    </div>
  );
};

// Barra de reproductor: el volumen baja a cero y la bocina se tacha
const Reproductor: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(27.34) || frame > f(30.25)) return null;
  const s = pop(frame, f(27.34), 10);
  const vol = interpolate(frame, [f(27.75), f(28.3)], [1, 0], clamp);
  return (
    <div style={{position: 'absolute', left: 90, right: 90, top: 520, transform: `scale(${s})`, opacity: fuera(frame, 30.25)}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 24, background: 'rgba(25,25,30,.88)', borderRadius: 30, padding: '22px 30px', boxShadow: caja}}>
        <svg width={70} height={70} viewBox="0 0 24 24">
          <path d="M4 9h4l5-4v14l-5-4H4z" fill={FL.blanco} />
          {vol > 0.05 ? <path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" stroke={FL.blanco} strokeWidth={2} fill="none" strokeLinecap="round" opacity={vol} />
            : <path d="M16 9l5 6M21 9l-5 6" stroke={FL.magenta} strokeWidth={2.6} strokeLinecap="round" />}
        </svg>
        <div style={{flex: 1, height: 14, borderRadius: 7, background: 'rgba(255,255,255,.25)', position: 'relative'}}>
          <div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: `${vol * 100}%`, borderRadius: 7, background: FL.lima}} />
          <div style={{position: 'absolute', top: -13, left: `calc(${vol * 100}% - 20px)`, width: 40, height: 40, borderRadius: '50%', background: FL.blanco}} />
        </div>
        <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 40, color: vol > 0.05 ? FL.blanco : FL.magenta, letterSpacing: -1, width: 190, whiteSpace: 'nowrap', textAlign: 'right'}}>{vol > 0.05 ? `${Math.round(vol * 100)}%` : 'sin audio'}</span>
      </div>
    </div>
  );
};

// Nota a mano que se escribe sola (revelado), con flecha opcional hacia abajo
const NotaUI: React.FC<{n: Nota}> = ({n}) => {
  const frame = useCurrentFrame();
  const rev = interpolate(frame, [f(n.t), f(n.t) + Math.max(6, n.text.length * 0.9)], [0, 100], clamp);
  const fl = interpolate(frame, [f(n.t) + 12, f(n.t) + 20], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', top: n.y, width: '100%', display: 'flex', justifyContent: 'center', opacity: fuera(frame, n.hasta)}}>
      <div style={{position: 'relative', transform: `rotate(${n.r}deg)`}}>
        <span style={{fontFamily: FF.mano, fontWeight: 700, fontSize: n.tam, color: n.color, whiteSpace: 'nowrap', display: 'inline-block', clipPath: `inset(-20% ${100 - rev}% -20% -5%)`, textShadow: sombra}}>{n.text}</span>
        {n.flecha && (
          <svg width={60} height={110} viewBox="0 0 60 110" style={{position: 'absolute', left: '50%', marginLeft: -30, top: -100}}>
            <path d="M30 104 Q40 60 30 14 M30 14 L14 32 M30 14 L46 32" stroke={n.color} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - fl} />
          </svg>
        )}
      </div>
    </div>
  );
};

// CTA: "COMENTA" + ERRORES en teclas de teclado que caen una por una
const PALABRA = 'ERRORES';
const T_TECLAS = 33.53, VEL_TECLAS = 0.08;
const Teclas: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(33.08) || frame > f(FL02_VIDEO)) return null;
  const sc = pop(frame, f(33.08), 10);
  const sh = pop(frame, f(34.12), 9);
  return (
    <div style={{position: 'absolute', top: 260, width: '100%', display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
      <div style={{transform: `scale(${sc}) rotate(-2deg)`, background: FL.lima, color: FL.charcoal, fontFamily: FF.grotesca, fontWeight: 700, fontSize: 36, letterSpacing: 5, padding: '10px 28px', borderRadius: 40, marginBottom: 26}}>COMENTA</div>
      <div style={{display: 'flex', gap: 10}}>
        {PALABRA.split('').map((ch, i) => {
          const t0 = f(T_TECLAS + i * VEL_TECLAS);
          const l = frame - t0;
          if (l < 0) return <div key={i} style={{width: 112}} />;
          const cae = interpolate(l, [0, 4], [-70, 0], {...clamp, easing: (x) => x * x});
          const presiona = l >= 4 && l < 7 ? 8 : 0;
          return (
            <div key={i} style={{width: 112, height: 124, opacity: Math.min(1, l / 2), transform: `translateY(${cae + presiona}px)`, borderRadius: 18, background: '#EDE9EE', boxShadow: `0 ${10 - presiona}px 0 #B9B3BB, 0 18px 26px rgba(25,25,30,.35)`,
              display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FF.grotesca, fontWeight: 800, fontSize: 70, color: FL.charcoal}}>{ch}</div>
          );
        })}
      </div>
      {frame >= f(34.12) && (
        <div style={{marginTop: 46, transform: `scale(${sh}) rotate(-2deg)`, background: FL.charcoal, color: FL.blanco, borderRadius: 28, padding: '16px 32px', fontFamily: FF.grotesca, fontWeight: 700, fontSize: 46, letterSpacing: -1, boxShadow: caja}}>
          te mando 10 hooks <span style={{fontFamily: FF.mano, color: FL.lima, fontSize: 60}}>que sí funcionan</span>
        </div>
      )}
    </div>
  );
};

// Burbujas (gancho y cierre)
const Burbujas: React.FC<{t: number; x: number; y: number; dur?: number}> = ({t, x, y, dur = 1.4}) => {
  const frame = useCurrentFrame();
  const local = frame - f(t);
  if (local < 0 || local > f(dur)) return null;
  const bs = [{dx: 0, r: 26, c: FL.magenta, lleno: false, d: 0}, {dx: 60, r: 14, c: FL.lima, lleno: true, d: 3}, {dx: -50, r: 18, c: FL.magenta, lleno: true, d: 5}, {dx: 30, r: 10, c: FL.blanco, lleno: false, d: 8}];
  return <>{bs.map((b, i) => { const l = local - b.d; if (l < 0) return null; const o = interpolate(l, [0, 3, f(dur) - 8, f(dur)], [0, 1, 1, 0], clamp);
    return <div key={i} style={{position: 'absolute', left: x + b.dx + Math.sin(l / 5 + i) * 10, top: y - l * 7, width: b.r * 2, height: b.r * 2, borderRadius: '50%', border: b.lleno ? 'none' : `6px solid ${b.c}`, background: b.lleno ? b.c : 'transparent', opacity: o}} />; })}</>;
};

const Cierre: React.FC = () => {
  const frame = useCurrentFrame();
  const s = pop(frame, 2, 12);
  const n = interpolate(frame, [12, 30], [0, 100], clamp);
  return (
    <AbsoluteFill style={{background: FL.paper, alignItems: 'center', justifyContent: 'center', opacity: interpolate(frame, [0, 6], [0, 1], clamp)}}>
      <Img src={staticFile('formulab/img/logo.png')} style={{width: 760, transform: `scale(${0.85 + 0.15 * s})`, opacity: s}} />
      <div style={{marginTop: 40, fontFamily: FF.mano, fontWeight: 700, fontSize: 72, color: FL.magenta, transform: 'rotate(-3deg)', clipPath: `inset(-20% ${100 - n}% -20% -5%)`}}>contenido que no se siente planeado</div>
      <Burbujas t={0.2} x={250} y={1350} dur={1.8} />
      <Burbujas t={0.5} x={820} y={1300} dur={1.5} />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------- sonidos ----
type Sfx = {t: number; src: string; v: number};
const TITULOS: {t: number; hasta: number; text: string; y: number; tam?: number}[] = [
  {t: 0.10, hasta: 1.75, text: 'tu contenido se siente', y: 300, tam: 72},
  ...ERRORES.map((e) => ({t: e.t + 0.45, hasta: e.hasta, text: e.titulo, y: 420, tam: 70})),
];
const sonidos = (): Sfx[] => {
  const out: Sfx[] = [...FX];
  const tecla = (t0: number, n: number, vel = 0.05) => { for (let i = 0; i < n; i++) out.push({t: t0 + i * vel, src: 'tecla', v: 0.3 + ((i * 37) % 10) / 60}); };
  for (const m of TITULOS) { out.push({t: m.t - 0.05, src: 'clic', v: 0.4}); tecla(m.t, m.text.length); }
  for (const e of ERRORES) { out.push({t: e.t, src: 'clic', v: 0.6}); out.push({t: e.t + 0.2, src: 'clic', v: 0.35}); }
  for (let i = 0; i < 3; i++) out.push({t: 1.78 + i * 0.133, src: 'clic', v: 0.5});
  out.push({t: 2.70, src: 'clic', v: 0.5});
  for (const p of PROMOS) out.push({t: p.t, src: 'mouse', v: 0.7});
  for (let i = 0; i < PROMOS.length; i++) out.push({t: CAEN + i * 0.1, src: 'clic', v: 0.4});
  for (const n of NOTAS) out.push({t: n.t, src: 'clic', v: 0.35});
  tecla(T_TECLAS, PALABRA.length, VEL_TECLAS);
  return out.filter((s) => s.v > 0);
};
const REF: Record<string, string[]> = {
  tecla: ['tecla-01', 'tecla-02', 'tecla-03', 'tecla-04', 'tecla-05', 'tecla-06', 'tecla-07', 'tecla-08', 'tecla-09', 'tecla-10'],
  clic: ['clic-palabra-1', 'clic-palabra-2', 'clic-palabra-3'],
  mouse: ['clic-icono-1', 'clic-icono-2', 'clic-icono-3'],
  brillo: ['brillo-titulo'],
  ping: ['ping-foto'],
};
const archivo = (src: string, i: number) => { const op = REF[src]; return op ? `formulab/sfx-ref/${op[i % op.length]}.wav` : `formulab/sfx/${src}.wav`; };
const Sonidos: React.FC = () => (
  <>{sonidos().map((s, i) => (
    <Sequence key={i} from={f(s.t)} durationInFrames={f(1.2)}><Audio src={staticFile(archivo(s.src, i))} volume={s.v} /></Sequence>
  ))}</>
);

const SelloUI: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(35.30) || frame > f(FL02_VIDEO)) return null;
  return <div style={{position: 'absolute', left: 760, top: 1560, transform: `scale(${pop(frame, f(35.30), 8)}) rotate(-8deg)`}}><Sello size={230} /></div>;
};

// ------------------------------------------------------------- montaje ----
export const FL02: React.FC<{portada?: boolean}> = ({portada = false}) => {
  const frame = useCurrentFrame();
  const vis = (t: number, hasta: number) => frame >= f(t) - 3 && frame <= f(hasta);
  return (
    <Portada.Provider value={portada}>
      <AbsoluteFill style={{background: FL.charcoal}}>
        <Sequence durationInFrames={f(FL02_VIDEO)}>
          <Video />
          {/* DETRÁS de Pau: stickers y gráficos */}
          <SelloAnuncio />
          <Contadores />
          {ERRORES.map((e, i) => vis(e.t, e.hasta) && <Numero key={i} t={e.t} hasta={e.hasta} num={e.num} />)}
          <Promos />
          <Globo />
          <Switch />
          <DolorSolucion />
          <Reproductor />
          {NOTAS.map((n, i) => vis(n.t, n.hasta) && n.y < 1000 && <NotaUI key={i} n={n} />)}
          <Burbujas t={0.4} x={960} y={780} dur={1.2} />
          <Persona />
          {/* AL FRENTE: lo que se tiene que leer */}
          <Anuncio />
          {TITULOS.map((m, i) => vis(m.t, m.hasta) && <Marca key={i} {...m} />)}
          <Gradilla />
          {NOTAS.map((n, i) => vis(n.t, n.hasta) && n.y >= 1000 && <NotaUI key={i} n={n} />)}
          <Teclas />
          <Subtitulo />
          <SelloUI />
        </Sequence>
        <Sequence from={f(FL02_VIDEO)}><Cierre /></Sequence>
        <Sonidos />
      </AbsoluteFill>
    </Portada.Provider>
  );
};
