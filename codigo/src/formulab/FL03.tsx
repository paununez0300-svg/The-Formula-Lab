import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import {FL, FF} from './marca';
import {Sello} from './FL01';
import words from './fl03-palabras.json';

// ============================================================================
// The Formula Lab · reel 03 · "la gente se va en el segundo 2 por el corte"
// El reel se edita con lo que dice: 3–4 cortes en los primeros 3 s, cortes en
// movimiento (whip) y cada texto entra CON el corte, sin animación de entrada.
// Elementos nuevos (distintos a FL01 y FL02):
//   - línea de tiempo de editor abajo: bloques por corte + cabezal magenta
//   - rótulos en cinta charcoal que aparecen secos con el corte
//   - claqueta que "cierra" para presentar cada ajuste (título a mano en la pizarra)
//   - forma de onda que se aplana en "nunca en silencio"
//   - cronómetro circular "0.8 s" y 4 marcas de tijera en "3 a 4 cortes"
//   - la palabra CORTE literalmente cortada en el CTA
// Stickers y gráficos van DETRÁS de Pau (persona recortada encima); subtítulo sencillo.
// ============================================================================

type W = {t: number; e: number; w: string};
const FPS = 30;
export const FL03_VIDEO = 34.40;
export const FL03_CIERRE = 2.0;
export const FL03_TOTAL = FL03_VIDEO + FL03_CIERRE;

const f = (s: number) => Math.round(s * FPS);
const limpia = (w: string) => w.toLowerCase().replace(/[.,;:!?¡¿"…]/g, '');
const pop = (frame: number, delay = 0, damping = 11) => spring({frame: frame - delay, fps: FPS, config: {damping, mass: 0.55, stiffness: 170}});
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const sombra = '0 0 3px rgba(25,25,30,.85), 0 3px 10px rgba(25,25,30,.7), 0 8px 26px rgba(25,25,30,.5)';
const caja = '0 12px 34px rgba(25,25,30,.25)';
const fuera = (frame: number, hasta: number) => interpolate(frame, [f(hasta) - 3, f(hasta)], [1, 0], clamp);

// ---------------------------------------------------------------- cortes ----
// z = zoom, x = encuadre (desplazamiento horizontal), whip = el corte entra con barrido
type Corte = {t: number; z: number; x?: number; whip?: boolean};
const CORTES: Corte[] = [
  // Pau: "tiene demasiados cortes muy rápido" → un corte cada ~2 s, barrido solo al abrir cada ajuste
  {t: 0, z: 1}, {t: 2.00, z: 1.18}, {t: 3.28, z: 1}, {t: 4.96, z: 1.14},
  {t: 7.36, z: 1, whip: true}, {t: 9.28, z: 1.14}, {t: 11.24, z: 1},
  {t: 12.96, z: 1.12, whip: true}, {t: 14.64, z: 1}, {t: 16.56, z: 1.14}, {t: 18.25, z: 1},
  {t: 20.92, z: 1.12, whip: true}, {t: 22.74, z: 1}, {t: 24.69, z: 1.14}, {t: 26.42, z: 1},
  {t: 27.85, z: 1.14, whip: true}, {t: 30.20, z: 1}, {t: 31.45, z: 1.12},
];
const corteEn = (t: number) => { let i = 0; CORTES.forEach((c, k) => { if (t >= c.t) i = k; }); return i; };

const AJUSTES = [
  {t: 7.36, hasta: 12.90, num: '01', titulo: 'corta en movimiento'},
  {t: 12.96, hasta: 20.88, num: '02', titulo: 'el hook va rápido'},
  {t: 20.92, hasta: 27.80, num: '03', titulo: 'el texto entra con el corte'},
];

// Rótulos: cinta charcoal que aparece SECA en el corte (sin animación de entrada)
type Rotulo = {t: number; hasta: number; text: string; y: number; r: number; acento?: string; color?: string};
const ROTULOS: Rotulo[] = [
  {t: 0.00, hasta: 2.00, text: 'se van en el segundo', acento: '2', y: 300, r: -3},
  {t: 2.00, hasta: 3.28, text: 'por el', acento: 'corte', y: 300, r: 2},
  {t: 3.28, hasta: 4.96, text: '3 ajustes', y: 300, r: -2},
  {t: 4.96, hasta: 7.30, text: 'el 3.º lo hace ver', acento: 'pro', y: 300, r: 2},
  {t: 21.98, hasta: 23.40, text: 'texto + corte', y: 470, r: -3, color: FL.lima},
  {t: 23.40, hasta: 25.83, text: 'cada plano · su texto', y: 470, r: 2},
  {t: 25.83, hasta: 26.90, text: 'se entiende sin audio', y: 470, r: -2},
  {t: 26.90, hasta: 27.80, text: 'hecho a', acento: 'propósito', y: 470, r: 3},
];

// Sonidos: "x:" = librería de efectos que mandó Pau (sfx-ref2); sin prefijo = teclas/clics del reel de referencia
const FX: {t: number; src: string; v: number}[] = [
  {t: 0.0, src: 'x:hook', v: 0.55},
  {t: 12.35, src: 'x:radio-beep', v: 0.35},
  {t: 15.47, src: 'x:gears', v: 0.45},
  {t: 26.90, src: 'x:metallic', v: 0.35},
  {t: 28.05, src: 'x:camera-charge', v: 0.4},
  {t: 28.69, src: 'x:camera-flash', v: 0.55},
  {t: 30.65, src: 'x:blade-whoosh', v: 0.7},
  {t: 30.82, src: 'x:impact', v: 0.5},
  {t: 31.45, src: 'clic', v: 0.5},
  {t: FL03_VIDEO + 0.15, src: 'brillo', v: 0.3},
];

// --------------------------------------------------------------- piezas ----
const Portada = React.createContext(false);

const useMovimiento = () => {
  const frame = useCurrentFrame();
  const i = corteEn(frame / FPS);
  const c = CORTES[i];
  const l = frame - f(c.t);
  // barrido (whip): entra desde un lado con desenfoque en 4 cuadros
  const wx = c.whip ? interpolate(l, [0, 4], [-260, 0], {...clamp, easing: (x) => 1 - Math.pow(1 - x, 3)}) : 0;
  const blur = c.whip && l < 4 ? (4 - l) * 3 : 0;
  // durante el barrido se agranda un poco para que nunca asome el borde negro
  const zw = c.z * (1 + Math.abs(wx) / 520);
  return {transform: `translateX(${(c.x ?? 0) + wx}px) scale(${zw})`, transformOrigin: '50% 42%', filter: blur ? `blur(${blur}px)` : undefined} as React.CSSProperties;
};

const Video: React.FC = () => (
  <AbsoluteFill style={useMovimiento()}>
    <OffthreadVideo src={staticFile('formulab/fl03-base.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
  </AbsoluteFill>
);
const Persona: React.FC = () => (
  <AbsoluteFill style={useMovimiento()}>
    <OffthreadVideo src={staticFile('formulab/fl03-persona.webm')} transparent muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
  </AbsoluteFill>
);

// Subtítulo palabra por palabra (Pau: "no salen palabra por palabra"): una sola palabra a la vez,
// blanca con sombra firme, sin cajas ni rebotes; se queda hasta la siguiente (o 0.35 s si hay pausa)
const Subtitulo: React.FC = () => {
  const frame = useCurrentFrame();
  if (React.useContext(Portada)) return null;
  const t = frame / FPS;
  const ws = words as W[];
  let i = -1;
  for (let k = 0; k < ws.length; k++) if (t >= ws[k].t - 0.03) i = k;
  if (i < 0 || t > FL03_VIDEO) return null;
  const w = ws[i];
  if (t > w.e + 0.35 && (i + 1 >= ws.length || ws[i + 1].t - w.e > 0.35)) return null;
  const txt = limpia(w.w);
  const corta = txt.length <= 3;
  return (
    <div style={{position: 'absolute', top: 1300, width: '100%', textAlign: 'center'}}>
      <span style={{fontFamily: FF.grotesca, fontWeight: corta ? 700 : 800, fontSize: corta ? 70 : 84, letterSpacing: -2.5, color: FL.blanco, textShadow: sombra}}>{txt}</span>
    </div>
  );
};

// Línea de tiempo de editor: un bloque por corte y el cabezal que avanza
const Timeline: React.FC = () => {
  const frame = useCurrentFrame();
  if (React.useContext(Portada)) return null;
  const t = frame / FPS;
  if (t > FL03_VIDEO) return null;
  const W = 900, x0 = 90;
  const X = (s: number) => x0 + (s / FL03_VIDEO) * W;
  const actual = corteEn(t);
  return (
    <div style={{position: 'absolute', left: 0, top: 1490, width: 1080, height: 70}}>
      <div style={{position: 'absolute', left: x0 - 10, top: 8, width: W + 20, height: 34, borderRadius: 12, background: 'rgba(25,25,30,.6)'}} />
      {CORTES.map((c, i) => {
        const fin = i + 1 < CORTES.length ? CORTES[i + 1].t : FL03_VIDEO;
        const visto = t >= c.t;
        return <div key={i} style={{position: 'absolute', left: X(c.t) + 1.5, top: 15, width: Math.max(2, X(fin) - X(c.t) - 3), height: 20, borderRadius: 4,
          background: i === actual ? FL.lima : visto ? 'rgba(200,240,38,.45)' : 'rgba(255,255,255,.18)'}} />;
      })}
      <div style={{position: 'absolute', left: X(t) - 2, top: 2, width: 4, height: 46, background: FL.magenta, borderRadius: 2}} />
      <div style={{position: 'absolute', left: X(t) - 9, top: -6, width: 18, height: 12, background: FL.magenta, clipPath: 'polygon(0 0,100% 0,50% 100%)'}} />
    </div>
  );
};

// Rótulo seco: aparece en el corte, sin animación (así se ve "hecho a propósito")
const RotuloUI: React.FC<{r: Rotulo}> = ({r}) => (
  <div style={{position: 'absolute', top: r.y, width: '100%', display: 'flex', justifyContent: 'center'}}>
    <div style={{transform: `rotate(${r.r}deg)`, background: r.color ?? FL.charcoal, padding: '10px 30px 16px', boxShadow: caja, display: 'flex', alignItems: 'baseline', gap: 16}}>
      <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 82, letterSpacing: -3.5, color: r.color ? FL.charcoal : FL.blanco, whiteSpace: 'nowrap'}}>{r.text}</span>
      {r.acento && <span style={{fontFamily: FF.mano, fontWeight: 700, fontSize: 110, color: FL.magenta, lineHeight: 0.7, display: 'inline-block', transform: 'rotate(-5deg)'}}>{r.acento}</span>}
    </div>
  </div>
);

// Claqueta que se cierra para presentar cada ajuste; el título va a mano en la pizarra
const Claqueta: React.FC<{t: number; hasta: number; num: string; titulo: string}> = ({t, hasta, num, titulo}) => {
  const frame = useCurrentFrame();
  const l = frame - f(t);
  const s = pop(frame, f(t), 12);
  const tapa = interpolate(l, [0, 5, 7], [-28, -28, 0], clamp);
  const rev = interpolate(frame, [f(t) + 7, f(t) + 7 + titulo.length * 0.8], [0, 100], clamp);
  const rayas = (
    <svg width={520} height={64} viewBox="0 0 520 64" style={{display: 'block'}}>
      <rect width={520} height={64} rx={10} fill={FL.charcoal} />
      {[0, 1, 2, 3, 4, 5, 6].map((k) => <path key={k} d={`M${k * 80 + 10} 64 L${k * 80 + 50} 0 L${k * 80 + 90} 0 L${k * 80 + 50} 64 Z`} fill={k % 2 ? FL.lima : FL.blanco} />)}
    </svg>
  );
  return (
    <div style={{position: 'absolute', left: 280, top: 150, transform: `scale(${s}) rotate(-3deg)`, transformOrigin: 'left top', opacity: fuera(frame, hasta)}}>
      <div style={{transform: `rotate(${tapa}deg)`, transformOrigin: '8px 60px'}}>{rayas}</div>
      <div style={{marginTop: 6, width: 520, background: FL.charcoal, borderRadius: 14, padding: '18px 26px 22px', boxShadow: caja}}>
        <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: FF.grotesca, fontWeight: 700, fontSize: 24, letterSpacing: 4, color: FL.lima}}>
          <span>AJUSTE</span><span>N.º {num}</span>
        </div>
        <div style={{height: 2, background: 'rgba(255,255,255,.25)', margin: '12px 0 8px'}} />
        <div style={{fontFamily: FF.mano, fontWeight: 700, fontSize: titulo.length > 22 ? 56 : 66, color: FL.blanco, lineHeight: 1.05, clipPath: `inset(-10% ${100 - rev}% -10% -2%)`}}>{titulo}</div>
      </div>
    </div>
  );
};

// Forma de onda que se aplana en "nunca en silencio"
const Onda: React.FC = () => {
  const frame = useCurrentFrame();
  const t0 = 11.24, plano = 12.35, hasta = 12.92;
  if (frame < f(t0) || frame > f(hasta)) return null;
  const s = pop(frame, f(t0), 10);
  const k = frame < f(plano) ? 1 : interpolate(frame, [f(plano), f(plano) + 4], [1, 0.04], clamp);
  const x = interpolate(frame, [f(plano) + 3, f(plano) + 9], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', top: 520, width: '100%', display: 'flex', justifyContent: 'center', transform: `scale(${s})`, opacity: fuera(frame, hasta)}}>
      <div style={{position: 'relative', background: 'rgba(25,25,30,.85)', borderRadius: 26, padding: '22px 30px', display: 'flex', gap: 7, alignItems: 'center', height: 150, boxShadow: caja}}>
        {Array.from({length: 26}).map((_, i) => {
          const h = (22 + 70 * Math.abs(Math.sin(i * 1.7 + frame / 3))) * k;
          return <div key={i} style={{width: 14, height: Math.max(4, h), borderRadius: 7, background: i % 5 === 0 ? FL.magenta : FL.lima}} />;
        })}
        {x > 0 && (
          <svg width={460} height={150} viewBox="0 0 460 150" style={{position: 'absolute', left: 0, top: 0}}>
            <path d="M40 20 L420 130 M420 20 L40 130" stroke={FL.magenta} strokeWidth={12} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - x} />
          </svg>
        )}
      </div>
    </div>
  );
};

// Cronómetro: "menos de un segundo" → 0.8 s
const Crono: React.FC = () => {
  const frame = useCurrentFrame();
  const t0 = 15.15, hasta = 16.50;
  if (frame < f(t0) || frame > f(hasta)) return null;
  const s = pop(frame, f(t0), 10);
  const p = interpolate(frame, [f(15.47), f(15.47) + 12], [0, 0.8], clamp);
  const R = 92, C = 2 * Math.PI * R;
  return (
    <div style={{position: 'absolute', left: 90, top: 470, transform: `scale(${s}) rotate(-4deg)`, opacity: fuera(frame, hasta)}}>
      <svg width={240} height={260} viewBox="0 0 240 260">
        <rect x={102} y={4} width={36} height={22} rx={6} fill={FL.blanco} />
        <circle cx={120} cy={140} r={112} fill={FL.charcoal} />
        <circle cx={120} cy={140} r={R} fill="none" stroke="rgba(255,255,255,.18)" strokeWidth={18} />
        <circle cx={120} cy={140} r={R} fill="none" stroke={FL.lima} strokeWidth={18} strokeLinecap="round" strokeDasharray={`${C * p} ${C}`} transform="rotate(-90 120 140)" />
        <text x={120} y={158} textAnchor="middle" fontFamily="Inter Tight" fontWeight={800} fontSize={54} fill={FL.blanco}>{p.toFixed(1)} s</text>
      </svg>
    </div>
  );
};

// "de tres a cuatro cortes": 4 marcas de tijera, una por cada corte real
const MARCAS = [18.25, 18.52, 18.80, 19.07];
const Marcas: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(18.2) || frame > f(20.85)) return null;
  return (
    <div style={{position: 'absolute', top: 500, width: '100%', display: 'flex', justifyContent: 'center', gap: 26, opacity: fuera(frame, 20.85)}}>
      {MARCAS.map((m, i) => {
        if (frame < f(m)) return <div key={i} style={{width: 120}} />;
        return (
          <div key={i} style={{width: 120, height: 150, borderRadius: 20, background: FL.charcoal, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', boxShadow: caja, transform: `rotate(${i % 2 ? 4 : -4}deg)`}}>
            <svg width={64} height={64} viewBox="0 0 24 24"><circle cx={6} cy={18} r={3} stroke={FL.lima} strokeWidth={2} fill="none" /><circle cx={18} cy={18} r={3} stroke={FL.lima} strokeWidth={2} fill="none" /><path d="M8 16 L17 3 M16 16 L7 3" stroke={FL.blanco} strokeWidth={2} strokeLinecap="round" /></svg>
            <span style={{fontFamily: FF.grotesca, fontWeight: 800, fontSize: 40, color: FL.blanco, marginTop: 4}}>{i + 1}</span>
          </div>
        );
      })}
    </div>
  );
};

// "más pro": destello cromado (sticker con sentido) detrás de Pau + nota a mano
const Pro: React.FC = () => {
  const frame = useCurrentFrame();
  const t0 = 29.56, hasta = 30.18;
  if (frame < f(28.69) || frame > f(hasta)) return null;
  const s = pop(frame, f(28.69), 8);
  const n = frame >= f(t0);
  return (
    <>
      <Img src={staticFile('formulab/stickers/destello-cromo.png')} style={{position: 'absolute', left: 700, top: 420, width: 300, transform: `scale(${s}) rotate(${frame * 2}deg)`, opacity: fuera(frame, hasta), filter: 'drop-shadow(0 14px 22px rgba(25,25,30,.3))'}} />
      {n && <div style={{position: 'absolute', left: 120, top: 520, fontFamily: FF.mano, fontWeight: 700, fontSize: 120, color: FL.lima, transform: `rotate(-6deg) scale(${pop(frame, f(t0), 8)})`, textShadow: sombra}}>más pro</div>}
    </>
  );
};

// CTA: "comenta" + CORTE, que una tijera literalmente corta en dos
const CTA: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(30.20) || frame > f(FL03_VIDEO)) return null;
  const s = pop(frame, f(30.20), 10);
  const c = frame - f(30.65);
  const linea = interpolate(c, [0, 5], [0, 1], clamp);
  const sep = c > 5 ? interpolate(c, [5, 11], [0, 1], {...clamp, easing: (x) => 1 - Math.pow(1 - x, 3)}) : 0;
  const palabra = (clip: string, dx: number, dy: number) => (
    <div style={{position: 'absolute', inset: 0, clipPath: clip, transform: `translate(${dx}px, ${dy}px)`}}>
      <div style={{background: FL.magenta, borderRadius: 26, padding: '6px 40px 18px', fontFamily: FF.grotesca, fontWeight: 800, fontSize: 170, letterSpacing: -6, color: FL.blanco, lineHeight: 1}}>corte</div>
    </div>
  );
  return (
    <div style={{position: 'absolute', top: 230, width: '100%', display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
      <div style={{transform: `scale(${s}) rotate(-2deg)`, background: FL.lima, color: FL.charcoal, fontFamily: FF.grotesca, fontWeight: 700, fontSize: 36, letterSpacing: 5, padding: '10px 28px', borderRadius: 40, marginBottom: 22}}>COMENTA</div>
      <div style={{position: 'relative', width: 540, height: 210, transform: `scale(${s})`}}>
        {palabra('polygon(0 0, 100% 0, 100% 38%, 0 62%)', -10 * sep, -5 * sep)}
        {palabra('polygon(0 62%, 100% 38%, 100% 100%, 0 100%)', 10 * sep, 5 * sep)}
        {sep > 0 && <svg width={600} height={210} viewBox="0 0 600 210" style={{position: 'absolute', left: -30, top: 0, overflow: 'visible'}}><path d="M0 141 L600 69" stroke={FL.lima} strokeWidth={6} strokeLinecap="round" /></svg>}
        {linea > 0 && linea < 1.01 && c < 12 && (
          <svg width={600} height={210} viewBox="0 0 600 210" style={{position: 'absolute', left: -30, top: 0, overflow: 'visible'}}>
            <path d="M0 140 L600 70" stroke={FL.lima} strokeWidth={8} strokeLinecap="round" strokeDasharray="18 12" pathLength={1} style={{strokeDasharray: 1, strokeDashoffset: 1 - linea}} />
          </svg>
        )}
      </div>
      {frame >= f(31.45) && (
        <div style={{marginTop: 40, transform: `scale(${pop(frame, f(31.45), 9)}) rotate(-2deg)`, background: FL.charcoal, color: FL.blanco, borderRadius: 28, padding: '16px 32px', fontFamily: FF.grotesca, fontWeight: 700, fontSize: 46, letterSpacing: -1, boxShadow: caja}}>
          te mando los <span style={{fontFamily: FF.mano, color: FL.lima, fontSize: 62}}>3 ajustes</span> de CapCut
        </div>
      )}
    </div>
  );
};

// Gradilla de progreso: aquí, 3 marcas en la línea de tiempo con el número del ajuste
const Marcadores: React.FC = () => {
  const frame = useCurrentFrame();
  if (React.useContext(Portada)) return null;
  const t = frame / FPS;
  if (t > FL03_VIDEO) return null;
  const X = (s: number) => 90 + (s / FL03_VIDEO) * 900;
  return (
    <>
      {AJUSTES.map((a, i) => (
        <div key={i} style={{position: 'absolute', left: X(a.t) - 18, top: 1452, width: 36, height: 30, borderRadius: 8, background: t >= a.t ? FL.magenta : 'rgba(25,25,30,.7)',
          fontFamily: FF.grotesca, fontWeight: 800, fontSize: 18, color: FL.blanco, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{a.num}</div>
      ))}
    </>
  );
};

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

const SelloUI: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < f(32.66) || frame > f(FL03_VIDEO)) return null;
  return <div style={{position: 'absolute', left: 790, top: 1180, transform: `scale(${pop(frame, f(32.66), 8)}) rotate(-8deg)`}}><Sello size={200} /></div>;
};

// ------------------------------------------------------------- sonidos ----
type Sfx = {t: number; src: string; v: number};
const sonidos = (): Sfx[] => {
  const out: Sfx[] = [...FX];
  // un sonido en cada corte (lo que Pau enseña: el corte se oye y se ve)
  CORTES.forEach((c, i) => { if (i > 0) out.push(c.whip ? {t: c.t - 0.05, src: 'x:blade-whoosh', v: 0.5} : {t: c.t, src: 'x:minimal-click', v: 0.4}); });
  for (const a of AJUSTES) { out.push({t: a.t + 0.2, src: 'x:impact', v: 0.45}); out.push({t: a.t + 0.3, src: 'x:paper', v: 0.35}); }
  for (const m of MARCAS) out.push({t: m, src: 'x:shutter', v: 0.4});
  out.push({t: 11.24, src: 'clic', v: 0.4});
  out.push({t: 30.20, src: 'clic', v: 0.55});
  out.push({t: 32.66, src: 'clic', v: 0.45});
  return out.filter((s) => s.v > 0);
};
const REF: Record<string, string[]> = {
  tecla: ['tecla-01', 'tecla-02', 'tecla-03', 'tecla-04', 'tecla-05', 'tecla-06', 'tecla-07', 'tecla-08', 'tecla-09', 'tecla-10'],
  clic: ['clic-palabra-1', 'clic-palabra-2', 'clic-palabra-3'],
  mouse: ['clic-icono-1', 'clic-icono-2', 'clic-icono-3'],
  brillo: ['brillo-titulo'],
  ping: ['ping-foto'],
};
const archivo = (src: string, i: number) => { if (src.startsWith('x:')) return `formulab/sfx-ref2/${src.slice(2)}.wav`; const op = REF[src]; return op ? `formulab/sfx-ref/${op[i % op.length]}.wav` : `formulab/sfx/${src}.wav`; };
const Sonidos: React.FC = () => (
  <>{sonidos().map((s, i) => (
    <Sequence key={i} from={f(s.t)} durationInFrames={f(1.2)}><Audio src={staticFile(archivo(s.src, i))} volume={s.v} /></Sequence>
  ))}</>
);

// ------------------------------------------------------------- montaje ----
export const FL03: React.FC<{portada?: boolean}> = ({portada = false}) => {
  const frame = useCurrentFrame();
  const vis = (t: number, hasta: number) => frame >= f(t) && frame < f(hasta);
  return (
    <Portada.Provider value={portada}>
      <AbsoluteFill style={{background: FL.charcoal}}>
        <Sequence durationInFrames={f(FL03_VIDEO)}>
          <Video />
          {/* DETRÁS de Pau */}
          {AJUSTES.map((a, i) => vis(a.t, a.hasta) && <Claqueta key={i} {...a} />)}
          <Onda />
          <Crono />
          <Marcas />
          <Pro />
          <Persona />
          {/* AL FRENTE */}
          {ROTULOS.map((r, i) => vis(r.t, r.hasta) && <RotuloUI key={i} r={r} />)}
          <CTA />
          <Subtitulo />
          <Timeline />
          <Marcadores />
          <SelloUI />
        </Sequence>
        <Sequence from={f(FL03_VIDEO)}><Cierre /></Sequence>
        <Sonidos />
      </AbsoluteFill>
    </Portada.Provider>
  );
};
