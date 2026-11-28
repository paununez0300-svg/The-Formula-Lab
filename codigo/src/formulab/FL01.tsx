import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {FL, FF} from './marca';
import words from './fl01-palabras.json';

// ============================================================================
// The Formula Lab · reel 01 · "tu plan de contenido para restaurantes en 90 seg"
// Estilo: hablado a cámara + textos que se escriben con teclado, palabras que
// entran con clic, stickers 3D de cromo/vidrio, tubo de ensayo que se llena.
// ============================================================================

type W = {t: number; e: number; w: string};
const FPS = 30;
export const FL01_VIDEO = 54.19; // duración del corte base (s)
export const FL01_CIERRE = 2.0;
export const FL01_TOTAL = FL01_VIDEO + FL01_CIERRE;

const f = (s: number) => Math.round(s * FPS);
const limpia = (w: string) => w.toLowerCase().replace(/[.,;:!?¡¿"…]/g, '');
const pop = (frame: number, delay = 0, damping = 11) => spring({frame: frame - delay, fps: FPS, config: {damping, mass: 0.55, stiffness: 170}});
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const sombra = '0 0 2px rgba(25,25,30,.55), 0 2px 6px rgba(25,25,30,.45), 0 6px 22px rgba(25,25,30,.45)';

// ---------------------------------------------------------------- datos ----
// Acercamientos por frase (jump cuts): t = inicio, z = zoom
const BLOQUES: {t: number; z: number}[] = [
  {t: 0, z: 1}, {t: 4.58, z: 1.14}, {t: 9.60, z: 1}, {t: 15.55, z: 1.14}, {t: 19.06, z: 1}, {t: 20.70, z: 1.28},
  {t: 21.62, z: 1}, {t: 22.72, z: 1.14}, {t: 25.72, z: 1}, {t: 29.18, z: 1.14}, {t: 33.98, z: 1}, {t: 37.56, z: 1.14},
  {t: 41.52, z: 1}, {t: 45.91, z: 1.12}, {t: 48.96, z: 1}, {t: 50.73, z: 1.12},
];

// Palabras del subtítulo que cambian a Caveat Bold (una por frase)
const CLAVES: Record<string, string> = {
  subir: FL.magenta, final: FL.magenta, promos: FL.magenta, antoja: FL.magenta, 'close-up': FL.magenta,
  antojo: FL.magenta, proceso: FL.magenta, más: FL.lima, confianza: FL.magenta, reservar: FL.magenta,
  mesas: FL.magenta, plan: FL.magenta, ojo: FL.lima, haces: FL.magenta, cual: FL.lima,
};

// Textos que se escriben letra por letra (con sonido de tecla en cada letra)
type Escrito = {t: number; hasta: number; text: string; y: number; acento?: string; tam?: number};
const ESCRITOS: Escrito[] = [
  {t: 0.2, hasta: 4.58, text: 'tu plan de contenido', y: 300, tam: 92},
  {t: 4.78, hasta: 8.28, text: 'ojo con el n.º 3', y: 300, tam: 84},
];

// Pasos numerados: etiqueta lima "FÓRMULA N.º 0X" + tarjeta charcoal que se escribe
const PASOS = [
  {t: 19.06, hasta: 25.72, num: '01', text: 'el plato en', acento: 'close-up'},
  {t: 25.72, hasta: 33.98, num: '02', text: 'detrás de la', acento: 'cocina'},
  {t: 33.98, hasta: 41.52, num: '03', text: 'la gente que', acento: 'reserva'},
];

// Chips que entran con clic (palabras regadas arriba, como la referencia)
type Chip = {t: number; hasta: number; text: string; x: number; y: number; r: number; tacha?: number; estilo?: 'oscuro' | 'lima' | 'tint'};
const CHIPS: Chip[] = [
  {t: 11.60, hasta: 17.78, text: 'fotos de promos', x: 90, y: 330, r: -4, tacha: 15.94},
  {t: 13.37, hasta: 17.78, text: 'tu menú', x: 640, y: 300, r: 5, tacha: 16.16},
  {t: 14.14, hasta: 17.78, text: 'vender todo el día', x: 250, y: 470, r: 2, tacha: 16.37},
  {t: 28.58, hasta: 33.90, text: 'el proceso', x: 600, y: 520, r: 5, estilo: 'tint'},
  {t: 36.23, hasta: 41.47, text: 'tu equipo', x: 110, y: 470, r: -5, estilo: 'tint'},
  {t: 36.90, hasta: 41.47, text: 'tus clientes', x: 560, y: 450, r: 4, estilo: 'tint'},
  {t: 43.82, hasta: 48.91, text: '01 · el antojo', x: 90, y: 300, r: -3, estilo: 'lima'},
  {t: 43.99, hasta: 48.91, text: '02 · el proceso', x: 90, y: 395, r: 2, estilo: 'lima'},
  {t: 44.31, hasta: 48.91, text: '03 · la gente', x: 90, y: 490, r: -2, estilo: 'lima'},
  {t: 45.91, hasta: 48.91, text: 'promociones', x: 640, y: 330, r: 6, tacha: 46.41},
];

// Notas a mano en Caveat (una palabra o frase corta, nunca párrafos)
type Nota = {t: number; hasta: number; text: string; x: number; y: number; r: number; color: string; tam?: number; flecha?: boolean};
const NOTAS: Nota[] = [
  {t: 3.40, hasta: 4.58, text: 'en 90 segundos', x: 300, y: 405, r: -4, color: FL.magenta, tam: 104},
  {t: 8.64, hasta: 9.60, text: 'quédate hasta el final', x: 200, y: 330, r: -3, color: FL.magenta, tam: 84, flecha: true},
  {t: 18.16, hasta: 19.04, text: 'lo que haces', x: 300, y: 560, r: -4, color: FL.magenta, tam: 110},
  {t: 24.09, hasta: 25.72, text: 'el antojo en primer plano', x: 150, y: 560, r: -3, color: FL.magenta, tam: 80},
  {t: 31.25, hasta: 33.90, text: 'todavía más', x: 120, y: 600, r: -5, color: FL.lima, tam: 90},
  {t: 38.55, hasta: 39.97, text: 'confianza', x: 520, y: 640, r: -4, color: FL.lima, tam: 100},
  {t: 47.00, hasta: 48.91, text: 'llenar sus mesas', x: 470, y: 520, r: -4, color: FL.magenta, tam: 96},
];

// Stickers: muy pocos y solo cuando dicen algo (literal o chiste): (Start en "para empezar" se quitó: Pau dijo que no venía al caso),
// cursor que hace scroll en "scroll" y cursor que da clic en enviar. Nunca de adorno.
type St = {t: number; hasta: number; src: string; x: number; y: number; w: number; r: number; mueve?: 'scroll' | 'clic'};
const STICKERS: St[] = [
  {t: 23.45, hasta: 25.62, src: 'cursor', x: 110, y: 680, w: 140, r: -8, mueve: 'scroll'},
  {t: 49.76, hasta: 50.97, src: 'cursor', x: 760, y: 470, w: 130, r: -6, mueve: 'clic'},
];

// Tubo de ensayo que se llena con cada paso
const TUBO = {t: 19.06, hasta: 41.52, niveles: [{t: 19.24, n: 1}, {t: 25.93, n: 2}, {t: 34.18, n: 3}]};

// Efectos sueltos
const FX: {t: number; src: string; v: number}[] = [
  {t: 0.0, src: 'brillo', v: 0.35},
  {t: 20.70, src: 'obturador', v: 0.8},
  {t: 23.45, src: 'mouse', v: 0.7},
  {t: 23.82, src: 'mouse', v: 0.45},
  {t: 40.26, src: 'ping', v: 0.35},
  {t: 50.13, src: 'mouse', v: 0.8},
  {t: FL01_VIDEO + 0.15, src: 'brillo', v: 0.35},
];

// ------------------------------------------------------------ componentes ----

const bloqueEn = (t: number) => {
  let b = BLOQUES[0];
  for (const x of BLOQUES) if (t >= x.t) b = x;
  return b;
};

const Video: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const b = bloqueEn(t);
  const local = frame - f(b.t);
  // el acercamiento entra con un empujoncito de 4 cuadros (se siente corte, no zoom lento)
  const z = b.z * interpolate(local, [0, 4], [1.025, 1], clamp);
  // destello blanco del "clic de cámara" en close-up
  const flash = frame >= f(20.70) ? interpolate(frame, [f(20.70), f(20.70) + 5], [0.55, 0], clamp) : 0;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{transform: `scale(${z})`, transformOrigin: '50% 45%'}}>
        <OffthreadVideo src={staticFile('formulab/fl01-base.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      {flash > 0 && <AbsoluteFill style={{background: 'white', opacity: flash}} />}
    </AbsoluteFill>
  );
};

// Subtítulo de una palabra, a la altura del pecho
const Subtitulo: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const ws = words as W[];
  let i = -1;
  for (let k = 0; k < ws.length; k++) if (t >= ws[k].t - 0.03) i = k;
  if (i < 0 || t > FL01_VIDEO) return null;
  const w = ws[i];
  if (t > w.e + 0.35 && (i + 1 >= ws.length || ws[i + 1].t - w.e > 0.35)) return null;
  const txt = limpia(w.w);
  const color = CLAVES[txt];
  const local = frame - f(w.t - 0.03);
  if (color) {
    const s = pop(frame, f(w.t - 0.03), 9);
    return (
      <div style={{position: 'absolute', top: 1290, width: '100%', textAlign: 'center'}}>
        <span style={{display: 'inline-block', fontFamily: FF.mano, fontWeight: 700, fontSize: 112, color, transform: `rotate(-4deg) scale(${0.6 + 0.4 * s})`, textShadow: sombra}}>{txt}</span>
      </div>
    );
  }
  const relleno = txt.length <= 3;
  return (
    <div style={{position: 'absolute', top: 1318, width: '100%', textAlign: 'center', opacity: local < 1 ? 0.6 : 1}}>
      <span style={{fontFamily: FF.grotesca, fontWeight: relleno ? 400 : 800, fontSize: relleno ? 66 : 84, letterSpacing: -2, color: FL.blanco, textShadow: sombra}}>{txt}</span>
    </div>
  );
};

// En la portada no va el cursor ni el subtítulo
const Portada = React.createContext(false);

const Cursor: React.FC<{visible: boolean}> = ({visible}) => {
  const frame = useCurrentFrame();
  if (React.useContext(Portada)) return null;
  return <span style={{opacity: visible && Math.floor(frame / 8) % 2 === 0 ? 1 : 0, fontWeight: 300, marginLeft: 4}}>|</span>;
};

const letrasEn = (frame: number, t0: number, n: number, vel = 0.055) => Math.max(0, Math.min(n, Math.floor((frame - f(t0)) / (vel * FPS)) + 1));

// Texto que se escribe sobre tarjeta charcoal
const EscritoUI: React.FC<{e: Escrito}> = ({e}) => {
  const frame = useCurrentFrame();
  const n = letrasEn(frame, e.t, e.text.length);
  const s = pop(frame, f(e.t) - 2, 14);
  const fin = interpolate(frame, [f(e.hasta) - 4, f(e.hasta)], [1, 0], clamp);
  return (
    <div style={{position: 'absolute', top: e.y - 80, width: '100%', display: 'flex', justifyContent: 'center', opacity: fin}}>
      <div style={{background: FL.charcoal, borderRadius: 30, padding: '18px 40px 22px', transform: `scale(${0.85 + 0.15 * s})`, boxShadow: '0 12px 40px rgba(25,25,30,.25)'}}>
        <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: e.tam ?? 84, letterSpacing: -3, color: FL.blanco, whiteSpace: 'nowrap'}}>
          {e.text.slice(0, n)}<Cursor visible={n <= e.text.length} />
        </span>
      </div>
    </div>
  );
};

// Etiqueta en mayúsculas (pastilla lima con texto charcoal)
const Etiqueta: React.FC<{text: string; y: number; t: number; hasta: number; fondo?: string; color?: string}> = ({text, y, t, hasta, fondo = FL.lima, color = FL.charcoal}) => {
  const frame = useCurrentFrame();
  const s = pop(frame, f(t), 10);
  const fin = interpolate(frame, [f(hasta) - 4, f(hasta)], [1, 0], clamp);
  return (
    <div style={{position: 'absolute', top: y, width: '100%', display: 'flex', justifyContent: 'center', opacity: fin}}>
      <div style={{background: fondo, color, fontFamily: FF.grotesca, fontWeight: 700, fontSize: 34, letterSpacing: 4, padding: '10px 26px', borderRadius: 40,
        transform: `translateY(${(1 - s) * -40}px) rotate(${-3 * s}deg)`, opacity: Math.min(1, s * 2)}}>{text}</div>
    </div>
  );
};

// Paso numerado
const Paso: React.FC<{p: (typeof PASOS)[number]}> = ({p}) => {
  const frame = useCurrentFrame();
  const t0 = p.t + 0.35;
  const n = letrasEn(frame, t0, p.text.length);
  const ta = t0 + p.text.length * 0.055 + 0.1;
  const sa = pop(frame, f(ta), 8);
  const fin = interpolate(frame, [f(p.hasta) - 4, f(p.hasta)], [1, 0], clamp);
  const s = pop(frame, f(p.t) + 4, 14);
  return (
    <>
      <Etiqueta text={`FÓRMULA N.º ${p.num}`} y={190} t={p.t} hasta={p.hasta} />
      <div style={{position: 'absolute', top: 270, width: '100%', display: 'flex', justifyContent: 'center', opacity: fin}}>
        <div style={{background: FL.charcoal, borderRadius: 30, padding: '16px 40px 22px', transform: `scale(${0.85 + 0.15 * s})`, opacity: Math.min(1, s * 2), display: 'flex', alignItems: 'baseline', gap: 18, boxShadow: '0 12px 40px rgba(25,25,30,.25)'}}>
          <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 78, letterSpacing: -3, color: FL.blanco, whiteSpace: 'nowrap'}}>
            {p.text.slice(0, n)}{frame < f(ta) && <Cursor visible />}
          </span>
          {frame >= f(ta) && (
            <span style={{fontFamily: FF.mano, fontWeight: 700, fontSize: 100, color: FL.magenta, display: 'inline-block', transform: `rotate(-4deg) scale(${sa})`, lineHeight: 0.8}}>{p.acento}</span>
          )}
        </div>
      </div>
    </>
  );
};

// Chip que entra con clic; puede tacharse con un trazo magenta
const ChipUI: React.FC<{c: Chip}> = ({c}) => {
  const frame = useCurrentFrame();
  const s = pop(frame, f(c.t), 9);
  const fin = interpolate(frame, [f(c.hasta) - 4, f(c.hasta)], [1, 0], clamp);
  const est = c.estilo ?? 'oscuro';
  const bg = est === 'lima' ? FL.lima : est === 'tint' ? FL.tint : FL.charcoal;
  const color = est === 'oscuro' ? FL.blanco : FL.charcoal;
  const tacha = c.tacha ? interpolate(frame, [f(c.tacha), f(c.tacha) + 6], [0, 1], clamp) : 0;
  return (
    <div style={{position: 'absolute', left: c.x, top: c.y, transform: `rotate(${c.r}deg) scale(${s})`, transformOrigin: 'center', opacity: fin}}>
      <div style={{position: 'relative', background: bg, color, fontFamily: FF.grotesca, fontWeight: 700, fontSize: 50, letterSpacing: -1.5, padding: '12px 30px 16px', borderRadius: 22, whiteSpace: 'nowrap', boxShadow: '0 10px 30px rgba(25,25,30,.22)', opacity: 1}}>
        <span style={{opacity: 1 - 0.35 * tacha}}>{c.text}</span>
        {tacha > 0 && (
          <div style={{position: 'absolute', left: 14, right: 14, top: '50%', height: 8, marginTop: 1, borderRadius: 8, background: FL.magenta,
            transform: `rotate(-2deg) scaleX(${tacha})`, transformOrigin: 'left center'}} />
        )}
      </div>
    </div>
  );
};

// Nota a mano que "se escribe" (revela de izquierda a derecha) y una flecha opcional
const NotaUI: React.FC<{n: Nota}> = ({n}) => {
  const frame = useCurrentFrame();
  const rev = interpolate(frame, [f(n.t), f(n.t) + Math.max(6, n.text.length * 0.9)], [0, 100], clamp);
  const fin = interpolate(frame, [f(n.hasta) - 4, f(n.hasta)], [1, 0], clamp);
  const s = pop(frame, f(n.t), 10);
  return (
    <div style={{position: 'absolute', left: 0, top: n.y, width: '100%', display: 'flex', justifyContent: 'center', opacity: fin}}>
      <div style={{position: 'relative', transform: `rotate(${n.r}deg) scale(${0.9 + 0.1 * s})`}}>
        <span style={{fontFamily: FF.mano, fontWeight: 700, fontSize: n.tam ?? 90, color: n.color, whiteSpace: 'nowrap', clipPath: `inset(-20% ${100 - rev}% -20% -5%)`, display: 'inline-block', textShadow: '0 3px 14px rgba(25,25,30,.35)'}}>{n.text}</span>
        {n.flecha && (
          <svg width={90} height={110} viewBox="0 0 90 110" style={{position: 'absolute', right: 20, top: 95}}>
            <path d="M15 8 Q70 30 52 98 M52 98 L34 78 M52 98 L70 80" stroke={n.color} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round"
              pathLength={1} strokeDasharray={1} strokeDashoffset={1 - interpolate(frame, [f(n.t) + 10, f(n.t) + 20], [0, 1], clamp)} />
          </svg>
        )}
      </div>
    </div>
  );
};

const StickerUI: React.FC<{s: St}> = ({s}) => {
  const frame = useCurrentFrame();
  const p = pop(frame, f(s.t), 8);
  const fin = interpolate(frame, [f(s.hasta) - 5, f(s.hasta)], [1, 0], clamp);
  const local = frame - f(s.t);
  const mecer = Math.sin(local / 9) * 3;
  let dx = 0, dy = 0, sc = 1;
  if (s.mueve === 'scroll') dy = -interpolate(local, [0, 10, 14, 24], [0, 0, 60, 60], clamp) + interpolate(local, [24, 34], [0, 60], clamp);
  if (s.mueve === 'clic') { dx = interpolate(local, [0, 10], [120, 0], clamp); dy = interpolate(local, [0, 10], [140, 0], clamp); sc = local > 11 && local < 14 ? 0.88 : 1; }
  return (
    <Img src={staticFile(s.src.includes('/') ? `formulab/${s.src}.png` : `formulab/img/${s.src}.png`)} style={{position: 'absolute', left: s.x + dx, top: s.y + dy, width: s.w, transform: `rotate(${s.r + mecer}deg) scale(${p * sc})`, opacity: fin, filter: 'drop-shadow(0 14px 22px rgba(25,25,30,.28))'}} />
  );
};

// Burbujas que suben (magenta y lima, solo contorno o relleno, sin degradados)
const Burbujas: React.FC<{t: number; x: number; y: number; dur?: number}> = ({t, x, y, dur = 1.4}) => {
  const frame = useCurrentFrame();
  const local = frame - f(t);
  if (local < 0 || local > f(dur)) return null;
  const bs = [
    {dx: 0, r: 26, c: FL.magenta, lleno: false, d: 0}, {dx: 60, r: 14, c: FL.lima, lleno: true, d: 3}, {dx: -50, r: 18, c: FL.magenta, lleno: true, d: 5},
    {dx: 30, r: 10, c: FL.blanco, lleno: false, d: 8}, {dx: -20, r: 22, c: FL.lima, lleno: false, d: 10},
  ];
  return (
    <>
      {bs.map((b, i) => {
        const l = local - b.d;
        if (l < 0) return null;
        const up = l * 7;
        const o = interpolate(l, [0, 3, f(dur) - 8, f(dur)], [0, 1, 1, 0], clamp);
        return <div key={i} style={{position: 'absolute', left: x + b.dx + Math.sin(l / 5 + i) * 10, top: y - up, width: b.r * 2, height: b.r * 2, borderRadius: '50%',
          border: b.lleno ? 'none' : `6px solid ${b.c}`, background: b.lleno ? b.c : 'transparent', opacity: o}} />;
      })}
    </>
  );
};

// Tubo de ensayo (trazo blanco del logo, líquido magenta) que se llena por paso
const Tubo: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(TUBO.t) || frame > f(TUBO.hasta)) return null;
  const s = pop(frame, f(TUBO.t), 10);
  const fin = interpolate(frame, [f(TUBO.hasta) - 5, f(TUBO.hasta)], [1, 0], clamp);
  let nivel = 0;
  for (const n of TUBO.niveles) nivel += spring({frame: frame - f(n.t), fps: FPS, config: {damping: 9}}) * (n.n === 1 ? 1 : 1);
  const alto = 230 * (nivel / 3);
  const ola = Math.sin(frame / 5) * 5;
  return (
    <div style={{position: 'absolute', left: 930, top: 560, transform: `rotate(10deg) scale(${s})`, opacity: fin}}>
      <svg width={110} height={330} viewBox="0 0 110 330">
        <defs><clipPath id="tubo"><path d="M22 34 L22 270 Q22 316 55 316 Q88 316 88 270 L88 34 Z" /></clipPath></defs>
        <g clipPath="url(#tubo)">
          <path d={`M0 ${316 - alto} Q27 ${316 - alto - ola} 55 ${316 - alto} T110 ${316 - alto} L110 330 L0 330 Z`} fill={FL.magenta} />
          {nivel > 0.5 && <circle cx={44} cy={300 - alto * 0.4} r={6} fill={FL.blanco} />}
          {nivel > 1.5 && <circle cx={66} cy={300 - alto * 0.7} r={5} fill={FL.blanco} />}
        </g>
        <path d="M22 34 L22 270 Q22 316 55 316 Q88 316 88 270 L88 34" stroke={FL.blanco} strokeWidth={9} fill="none" strokeLinejoin="round" />
        <rect x={8} y={18} width={94} height={20} rx={10} stroke={FL.blanco} strokeWidth={9} fill="none" />
      </svg>
      <div style={{position: 'absolute', top: 336, width: 110, textAlign: 'center', fontFamily: FF.grotesca, fontWeight: 800, fontSize: 34, color: FL.blanco, textShadow: sombra}}>{Math.min(3, Math.round(nivel))}/3</div>
    </div>
  );
};

// Caja de comentario: "plan" se escribe y se envía (CTA)
const Comentario: React.FC = () => {
  const frame = useCurrentFrame();
  const t0 = 48.96, tEscribe = 49.51, tEnvia = 50.13, hasta = FL01_VIDEO;
  if (frame < f(t0) || frame > f(hasta)) return null;
  const s = pop(frame, f(t0), 11);
  const palabra = 'PLAN';
  const n = letrasEn(frame, tEscribe, palabra.length, 0.1);
  const enviado = frame >= f(tEnvia);
  const se = pop(frame, f(tEnvia), 8);
  return (
    <div style={{position: 'absolute', top: 260, width: '100%', display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${s})`}}>
      <div style={{fontFamily: FF.grotesca, fontWeight: 700, fontSize: 34, letterSpacing: 4, color: FL.charcoal, background: FL.lima, padding: '8px 22px', borderRadius: 40, marginBottom: 18}}>COMENTA</div>
      <div style={{display: 'flex', alignItems: 'center', gap: 20, background: FL.blanco, borderRadius: 60, padding: '18px 20px 18px 40px', width: 640, boxShadow: '0 14px 40px rgba(25,25,30,.25)'}}>
        <span style={{flex: 1, fontFamily: FF.grotesca, fontWeight: 800, fontSize: 62, letterSpacing: -1, color: enviado ? FL.gris : FL.charcoal}}>
          {enviado ? '' : palabra.slice(0, frame >= f(tEscribe) ? n : 0)}{!enviado && <Cursor visible />}
          {enviado && <span style={{fontFamily: FF.mano, fontWeight: 700, fontSize: 64, color: FL.deep}}>¡enviado!</span>}
        </span>
        <div style={{width: 84, height: 84, borderRadius: '50%', background: FL.magenta, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${enviado ? 1 + 0.15 * (1 - se) : 1})`}}>
          <svg width={44} height={44} viewBox="0 0 24 24"><path d="M3 10.86 L21 3 L13.5 21 L11 13 Z" fill={FL.blanco} /></svg>
        </div>
      </div>
      {enviado && (
        <div style={{marginTop: 26, alignSelf: 'center', transform: `scale(${se}) rotate(-3deg)`, background: FL.charcoal, color: FL.blanco, borderRadius: 28, padding: '16px 30px', fontFamily: FF.grotesca, fontWeight: 700, fontSize: 44, letterSpacing: -1}}>
          te mando el plan <span style={{fontFamily: FF.mano, color: FL.lima, fontSize: 58}}>escrito</span>
        </div>
      )}
    </div>
  );
};

// Mensaje directo que llega ("te escriben para reservar")
const DM: React.FC = () => {
  const frame = useCurrentFrame();
  const t0 = 40.07, hasta = 41.52;
  if (frame < f(t0) || frame > f(hasta)) return null;
  const s = pop(frame, f(t0), 9);
  const fin = interpolate(frame, [f(hasta) - 4, f(hasta)], [1, 0], clamp);
  return (
    <div style={{position: 'absolute', left: 90, top: 600, transform: `scale(${s}) rotate(-3deg)`, transformOrigin: 'left bottom', opacity: fin}}>
      <div style={{background: FL.blanco, borderRadius: '34px 34px 34px 8px', padding: '18px 30px', boxShadow: '0 12px 34px rgba(25,25,30,.25)', fontFamily: FF.grotesca, fontWeight: 700, fontSize: 40, color: FL.charcoal, letterSpacing: -1}}>
        ¿tienen mesa para hoy?
      </div>
    </div>
  );
};

// Sello circular de la marca (cierra el CTA)
export const Sello: React.FC<{size?: number}> = ({size = 260}) => {
  const frame = useCurrentFrame();
  const txt = 'CONTENIDO ORGÁNICO · THE FORMULAB · ';
  return (
    <svg width={size} height={size} viewBox="0 0 200 200" style={{transform: `rotate(${frame * 1.2}deg)`}}>
      <circle cx={100} cy={100} r={98} fill={FL.magenta} />
      <circle cx={100} cy={100} r={52} fill={FL.charcoal} />
      <defs><path id="anillo" d="M100 100 m-74 0 a74 74 0 1 1 148 0 a74 74 0 1 1 -148 0" /></defs>
      <text fontFamily="Inter Tight" fontWeight={800} fontSize={16.90} letterSpacing={2.22} fill={FL.charcoal}>
        <textPath href="#anillo" textLength={462} lengthAdjust="spacing">{txt}</textPath>
      </text>
      <circle cx={88} cy={92} r={16} fill={FL.lima} />
      <circle cx={114} cy={112} r={9} fill={FL.magenta} />
      <circle cx={112} cy={84} r={5} fill={FL.blanco} />
    </svg>
  );
};

const SelloUI: React.FC = () => {
  const frame = useCurrentFrame();
  const t0 = 50.87;
  if (frame < f(t0) || frame > f(FL01_VIDEO)) return null;
  const s = pop(frame, f(t0), 8);
  return <div style={{position: 'absolute', left: 760, top: 1560, transform: `scale(${s}) rotate(-8deg)`}}><Sello size={230} /></div>;
};

// Cierre: logo sobre fondo claro (nunca recoloreado ni animado letra por letra)
const Cierre: React.FC = () => {
  const frame = useCurrentFrame();
  const s = pop(frame, 2, 12);
  const n = interpolate(frame, [12, 30], [0, 100], clamp);
  const entra = interpolate(frame, [0, 6], [0, 1], clamp);
  return (
    <AbsoluteFill style={{background: FL.paper, alignItems: 'center', justifyContent: 'center', opacity: entra}}>
      <Img src={staticFile('formulab/img/logo.png')} style={{width: 760, transform: `scale(${0.85 + 0.15 * s})`, opacity: s}} />
      <div style={{marginTop: 40, fontFamily: FF.mano, fontWeight: 700, fontSize: 72, color: FL.magenta, transform: 'rotate(-3deg)', clipPath: `inset(-20% ${100 - n}% -20% -5%)`}}>contenido que no se siente planeado</div>
      <Burbujas t={0.2} x={250} y={1350} dur={1.8} />
      <Burbujas t={0.5} x={820} y={1300} dur={1.5} />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------- sonidos ----
type Sfx = {t: number; src: string; v: number};
const sonidos = (): Sfx[] => {
  const out: Sfx[] = [...FX];
  const tecla = (t0: number, n: number, vel = 0.055) => {
    for (let i = 0; i < n; i++) {
      const ch = i;
      out.push({t: t0 + ch * vel, src: 'tecla', v: 0.3 + ((i * 37) % 10) / 60});
    }
  };
  for (const e of ESCRITOS) { tecla(e.t, e.text.replace(/ /g, '').length + e.text.split(' ').length - 1); out.push({t: e.t - 0.05, src: 'clic', v: 0.4}); }
  for (const p of PASOS) {
    out.push({t: p.t, src: 'clic', v: 0.6});
    tecla(p.t + 0.35, p.text.length);
    out.push({t: p.t + 0.35 + p.text.length * 0.055 + 0.1, src: 'clic', v: 0.45});
  }
  for (const c of CHIPS) { out.push({t: c.t, src: 'clic', v: 0.55}); if (c.tacha) out.push({t: c.tacha, src: 'tecla', v: 0.0}); }
  for (const s of STICKERS) if (!s.mueve && s.src !== 'lupa') out.push({t: s.t, src: 'clic', v: 0.5});
  for (const n of NOTAS) out.push({t: n.t, src: 'clic', v: 0.35});
  for (const l of TUBO.niveles) out.push({t: l.t, src: 'clic', v: 0.4});
  out.push({t: 9.60, src: 'clic', v: 0.6});
  out.push({t: 0.05, src: 'clic', v: 0.55});
  tecla(49.51, 4, 0.1);
  out.push({t: 48.96, src: 'clic', v: 0.55});
  out.push({t: 50.87, src: 'clic', v: 0.5});
  return out.filter((s) => s.v > 0);
};

// Sonidos sacados del reel de referencia que eligió Pau (separados de la voz con Demucs):
// cada tecla y cada clic rota entre varias tomas reales para que no suene repetido.
const REF: Record<string, string[]> = {
  tecla: ['tecla-01', 'tecla-02', 'tecla-03', 'tecla-04', 'tecla-05', 'tecla-06', 'tecla-07', 'tecla-08', 'tecla-09', 'tecla-10'],
  clic: ['clic-palabra-1', 'clic-palabra-2', 'clic-palabra-3'],
  mouse: ['clic-icono-1', 'clic-icono-2', 'clic-icono-3'],
  brillo: ['brillo-titulo'],
  ping: ['ping-foto'],
};
const archivo = (src: string, i: number) => {
  const op = REF[src];
  return op ? `formulab/sfx-ref/${op[i % op.length]}.wav` : `formulab/sfx/${src}.wav`;
};

const Sonidos: React.FC = () => (
  <>
    {sonidos().map((s, i) => (
      <Sequence key={i} from={f(s.t)} durationInFrames={f(1.2)}>
        <Audio src={staticFile(archivo(s.src, i))} volume={s.v} />
      </Sequence>
    ))}
  </>
);

// ------------------------------------------------------------- montaje ----
export const FL01: React.FC<{portada?: boolean}> = ({portada = false}) => {
  const frame = useCurrentFrame();
  const vis = (t: number, hasta: number) => frame >= f(t) && frame <= f(hasta);
  return (
    <Portada.Provider value={portada}>
    <AbsoluteFill style={{background: FL.charcoal}}>
      <Sequence durationInFrames={f(FL01_VIDEO)}>
        <Video />
        {!portada && <Subtitulo />}
        {/* gancho */}
        {vis(0, 4.58) && <Etiqueta text="PARA RESTAURANTES" y={160} t={0.05} hasta={4.58} />}
        {ESCRITOS.map((e, i) => vis(e.t - 0.1, e.hasta) && <EscritoUI key={i} e={e} />)}
        <Burbujas t={0.4} x={960} y={780} dur={1.2} />
        {/* el error */}
        {vis(9.60, 19.04) && <Etiqueta text="EL ERROR" y={200} t={9.60} hasta={19.04} fondo={FL.magenta} color={FL.charcoal} />}
        {/* pasos */}
        {PASOS.map((p, i) => vis(p.t, p.hasta) && <Paso key={i} p={p} />)}
        <Tubo />
        <DM />
        {/* chips, notas y stickers */}
        {CHIPS.map((c, i) => vis(c.t, c.hasta) && <ChipUI key={i} c={c} />)}
        {NOTAS.map((n, i) => vis(n.t, n.hasta) && <NotaUI key={i} n={n} />)}
        {STICKERS.map((s, i) => vis(s.t, s.hasta) && <StickerUI key={i} s={s} />)}
        {/* resumen */}
        {vis(41.52, 48.91) && <Etiqueta text="EN POCAS PALABRAS" y={200} t={41.52} hasta={48.91} fondo={FL.magenta} color={FL.charcoal} />}
        {/* CTA */}
        <Comentario />
        <SelloUI />
      </Sequence>
      <Sequence from={f(FL01_VIDEO)}>
        <Cierre />
      </Sequence>
      <Sonidos />
    </AbsoluteFill>
    </Portada.Provider>
  );
};
