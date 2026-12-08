/*
 * Il Secchiello Magico - disegni da colorare.
 *
 * Ogni disegno e' un frammento SVG in un riquadro 400x400.
 * Le forme hanno riempimento bianco di default: l'ordine in cui sono scritte
 * conta (quelle dopo coprono quelle prima), cosi' ogni zona chiusa diventa
 * un'area colorabile con il secchiello.
 *   class="l"     -> linea senza riempimento (bocche, baffi, raggi...)
 *   fill="${INK}"  -> parte scura che non si colora (occhi, nasi...)
 */
(function () {
  'use strict';

  const INK = '#2E2A3B';
  const D = `fill="${INK}"`;
  const f = (n) => Math.round(n * 10) / 10;

  const eye = (x, y, r = 10) =>
    `<circle cx="${x}" cy="${y}" r="${r}" ${D}/>` +
    `<circle cx="${f(x - r * 0.3)}" cy="${f(y - r * 0.3)}" r="${f(r * 0.32)}" fill="#fff" stroke="none"/>`;

  const bigEye = (x, y, r = 20) =>
    `<circle cx="${x}" cy="${y}" r="${r}"/>` + eye(x, y + r * 0.1, r * 0.5);

  const smile = (x, y, w = 20, h = w) =>
    `<path class="l" d="M${x - w} ${y} Q${x} ${y + h} ${x + w} ${y}"/>`;

  const starPts = (cx, cy, ro, ri, n = 5, rot = -90) => {
    const p = [];
    for (let i = 0; i < n * 2; i++) {
      const r = i % 2 ? ri : ro;
      const a = ((rot + (i * 180) / n) * Math.PI) / 180;
      p.push(f(cx + r * Math.cos(a)) + ',' + f(cy + r * Math.sin(a)));
    }
    return p.join(' ');
  };
  const star = (cx, cy, ro, ri, extra = '') =>
    `<polygon points="${starPts(cx, cy, ro, ri)}" ${extra}/>`;

  // Cerchio "a nuvoletta" (chiome, criniere, nuvole)
  const scallop = (cx, cy, r, n, b) => {
    let d = '';
    for (let i = 0; i < n; i++) {
      const a0 = (i / n) * 2 * Math.PI;
      const a1 = ((i + 1) / n) * 2 * Math.PI;
      const am = (a0 + a1) / 2;
      if (i === 0) d += `M${f(cx + r * Math.cos(a0))} ${f(cy + r * Math.sin(a0))}`;
      d += ` Q${f(cx + (r + b * 2) * Math.cos(am))} ${f(cy + (r + b * 2) * Math.sin(am))} ${f(cx + r * Math.cos(a1))} ${f(cy + r * Math.sin(a1))}`;
    }
    return d + ' Z';
  };

  const cloud = (cx, cy, s = 1) => {
    const p = (x, y) => `${f(cx + x * s)} ${f(cy + y * s)}`;
    return `<path d="M${p(-60, 20)} Q${p(-85, 15)} ${p(-70, -10)} Q${p(-70, -40)} ${p(-35, -35)} Q${p(-20, -65)} ${p(10, -55)} Q${p(40, -70)} ${p(55, -35)} Q${p(90, -35)} ${p(80, 0)} Q${p(90, 25)} ${p(60, 25)} Z"/>`;
  };

  // Terreno ondulato da y in giu'
  const ground = (y, a = 12) =>
    `<path d="M-10 ${y} Q100 ${y - a} 200 ${y} Q300 ${y + a} 410 ${y} L410 410 L-10 410 Z"/>`;

  // Onde del mare da y in giu'
  const waves = (y, a = 14, len = 50) => {
    let d = `M-10 ${y}`;
    for (let x = -10, k = 0; x < 410; x += len, k++) {
      d += ` Q${x + len / 2} ${y + (k % 2 ? a : -a)} ${x + len} ${y}`;
    }
    return `<path d="${d} L410 410 L-10 410 Z"/>`;
  };

  const ellPath = (cx, cy, rx, ry) =>
    `M${cx - rx} ${cy} A${rx} ${ry} 0 1 0 ${cx + rx} ${cy} A${rx} ${ry} 0 1 0 ${cx - rx} ${cy} Z`;

  const wheel = (x, y, r, h = r * 0.4) =>
    `<circle cx="${x}" cy="${y}" r="${r}"/><circle cx="${x}" cy="${y}" r="${f(h)}"/>`;

  const clip = (id, shape, content) =>
    `<clipPath id="${id}">${shape}</clipPath><g clip-path="url(#${id})">${content}</g>`;

  const smallStars = (list) => list.map(([x, y, r]) => star(x, y, r, r * 0.45)).join('');

  // ---------------------------------------------------------------- ANIMALI
  const animali = [
    {
      name: 'Gatto',
      svg: `
        <path d="M285 330 Q375 325 352 225 Q348 208 332 222 Q350 292 285 300 Z"/>
        <ellipse cx="200" cy="318" rx="95" ry="62"/>
        <ellipse cx="160" cy="378" rx="26" ry="14"/><ellipse cx="240" cy="378" rx="26" ry="14"/>
        <polygon points="118,132 126,42 190,92"/><polygon points="282,132 274,42 210,92"/>
        <polygon points="135,112 137,70 168,96"/><polygon points="265,112 263,70 232,96"/>
        <circle cx="200" cy="175" r="90"/>
        ${eye(165, 162, 11)}${eye(235, 162, 11)}
        <polygon points="188,192 212,192 200,205" ${D}/>
        <path class="l" d="M200 205 Q192 224 176 216 M200 205 Q208 224 224 216"/>
        <path class="l" d="M140 198 L88 188 M140 210 L90 222 M260 198 L312 188 M260 210 L310 222"/>
      `,
    },
    {
      name: 'Cane',
      svg: `
        <path d="M272 312 Q335 290 322 235 Q340 238 338 272 Q332 312 282 334 Z"/>
        <ellipse cx="200" cy="325" rx="85" ry="60"/>
        <ellipse cx="160" cy="380" rx="25" ry="13"/><ellipse cx="240" cy="380" rx="25" ry="13"/>
        <circle cx="200" cy="170" r="85"/>
        <ellipse cx="225" cy="118" rx="22" ry="17"/>
        <ellipse cx="120" cy="180" rx="28" ry="62" transform="rotate(15 120 180)"/>
        <ellipse cx="280" cy="180" rx="28" ry="62" transform="rotate(-15 280 180)"/>
        <path d="M188 228 Q186 266 202 264 Q216 262 214 228 Z"/>
        <ellipse cx="200" cy="210" rx="42" ry="30"/>
        <ellipse cx="200" cy="194" rx="15" ry="10" ${D}/>
        <path class="l" d="M200 204 L200 220 M178 220 Q200 236 222 220"/>
        ${eye(166, 160, 11)}${eye(234, 160, 11)}
      `,
    },
    {
      name: 'Coniglio',
      svg: `
        <circle cx="284" cy="342" r="24"/>
        <ellipse cx="200" cy="320" rx="85" ry="64"/>
        <ellipse cx="155" cy="380" rx="30" ry="14"/><ellipse cx="245" cy="380" rx="30" ry="14"/>
        <ellipse cx="163" cy="88" rx="25" ry="68" transform="rotate(-8 163 88)"/>
        <ellipse cx="163" cy="92" rx="11" ry="46" transform="rotate(-8 163 92)"/>
        <ellipse cx="237" cy="88" rx="25" ry="68" transform="rotate(8 237 88)"/>
        <ellipse cx="237" cy="92" rx="11" ry="46" transform="rotate(8 237 92)"/>
        <circle cx="200" cy="195" r="72"/>
        <circle cx="152" cy="216" r="13"/><circle cx="248" cy="216" r="13"/>
        ${eye(172, 184, 10)}${eye(228, 184, 10)}
        <rect x="190" y="222" width="20" height="17" rx="3"/>
        <ellipse cx="200" cy="209" rx="10" ry="7" ${D}/>
        <path class="l" d="M200 216 Q190 230 178 224 M200 216 Q210 230 222 224"/>
      `,
    },
    {
      name: 'Orso',
      svg: `
        <ellipse cx="200" cy="330" rx="95" ry="65"/>
        <ellipse cx="200" cy="345" rx="52" ry="38"/>
        <ellipse cx="118" cy="318" rx="25" ry="42" transform="rotate(20 118 318)"/>
        <ellipse cx="282" cy="318" rx="25" ry="42" transform="rotate(-20 282 318)"/>
        <circle cx="125" cy="100" r="32"/><circle cx="125" cy="100" r="16"/>
        <circle cx="275" cy="100" r="32"/><circle cx="275" cy="100" r="16"/>
        <circle cx="200" cy="180" r="90"/>
        <ellipse cx="200" cy="216" rx="42" ry="32"/>
        <ellipse cx="200" cy="202" rx="14" ry="9" ${D}/>
        <path class="l" d="M200 211 L200 226 M184 230 Q200 242 216 230"/>
        ${eye(165, 165, 11)}${eye(235, 165, 11)}
      `,
    },
    {
      name: 'Maiale',
      svg: `
        <path d="M96 150 Q58 110 64 66 Q68 56 78 60 Q130 82 152 104 Z"/><path d="M104 128 Q82 104 80 80 Q116 94 134 108 Z"/>
        <path d="M304 150 Q342 110 336 66 Q332 56 322 60 Q270 82 248 104 Z"/><path d="M296 128 Q318 104 320 80 Q284 94 266 108 Z"/>
        <circle cx="200" cy="205" r="115"/>
        ${eye(155, 172, 11)}${eye(245, 172, 11)}
        <circle cx="125" cy="245" r="16"/><circle cx="275" cy="245" r="16"/>
        <ellipse cx="200" cy="238" rx="52" ry="36"/>
        <ellipse cx="182" cy="238" rx="8" ry="14" ${D}/><ellipse cx="218" cy="238" rx="8" ry="14" ${D}/>
        ${smile(200, 292, 28, 14)}
      `,
    },
    {
      name: 'Mucca',
      svg: `
        <path d="M145 98 Q108 64 124 32 Q140 68 170 84 Z"/>
        <path d="M255 98 Q292 64 276 32 Q260 68 230 84 Z"/>
        <ellipse cx="95" cy="148" rx="42" ry="20" transform="rotate(-20 95 148)"/>
        <ellipse cx="305" cy="148" rx="42" ry="20" transform="rotate(20 305 148)"/>
        <ellipse cx="200" cy="170" rx="85" ry="92"/>
        ${clip('h', '<ellipse cx="200" cy="170" rx="85" ry="92"/>', `
          <path d="M100 90 Q160 80 168 118 Q170 155 132 158 Q105 160 95 130 Z"/>
          <path d="M240 175 Q280 160 300 190 Q300 230 262 226 Q236 210 240 175 Z"/>`)}
        <ellipse cx="200" cy="170" rx="85" ry="92" class="l"/>
        ${eye(162, 160, 11)}${eye(238, 160, 11)}
        <ellipse cx="200" cy="246" rx="72" ry="48"/>
        <ellipse cx="176" cy="244" rx="10" ry="14" ${D}/><ellipse cx="224" cy="244" rx="10" ry="14" ${D}/>
        ${smile(200, 274, 22, 12)}
      `,
    },
    {
      name: 'Pulcino',
      svg: `
        <circle cx="200" cy="240" r="100"/>
        <ellipse cx="118" cy="238" rx="25" ry="45" transform="rotate(25 118 238)"/>
        <ellipse cx="282" cy="238" rx="25" ry="45" transform="rotate(-25 282 238)"/>
        <circle cx="200" cy="130" r="62"/>
        <path class="l" d="M196 70 Q184 44 200 36 M206 70 Q214 42 232 46"/>
        <circle cx="160" cy="150" r="10"/><circle cx="240" cy="150" r="10"/>
        <polygon points="182,136 218,136 200,160"/>
        ${eye(178, 118, 9)}${eye(222, 118, 9)}
        <path d="M88 290 L120 265 L150 295 L180 262 L210 295 L240 262 L270 295 L300 265 L314 290 Q322 386 200 386 Q80 386 88 290 Z"/>
      `,
    },
    {
      name: 'Leone',
      svg: `
                <path d="${scallop(200, 190, 118, 14, 12)}"/>
        <circle cx="138" cy="118" r="26"/><circle cx="262" cy="118" r="26"/>
        <circle cx="200" cy="195" r="86"/>
        ${eye(167, 178, 11)}${eye(233, 178, 11)}
        <ellipse cx="200" cy="232" rx="46" ry="30"/>
        <polygon points="185,212 215,212 200,228" ${D}/>
        <path class="l" d="M200 228 L200 240 M182 244 Q200 256 218 244"/>
        <circle cx="175" cy="232" r="3" ${D}/><circle cx="225" cy="232" r="3" ${D}/>
      `,
    },
    {
      name: 'Elefante',
      svg: `
        ${ground(368, 6)}
        <path class="l" d="M348 222 Q372 240 364 272"/>
        <path d="M358 266 Q372 272 368 288 Q356 286 358 266 Z"/>
        <rect x="186" y="262" width="42" height="92" rx="16"/><rect x="298" y="262" width="42" height="92" rx="16"/>
        <ellipse cx="250" cy="232" rx="106" ry="76"/>
        <rect x="150" y="270" width="44" height="94" rx="16"/><rect x="262" y="270" width="44" height="94" rx="16"/>
        <path d="M74 196 Q32 186 28 134 Q28 116 42 118 Q52 120 50 136 Q52 162 84 170 Z"/>
        <circle cx="132" cy="176" r="72"/>
        <path d="M168 122 Q226 112 230 176 Q232 238 176 236 Q150 232 152 196 Z"/>
        <path d="M176 142 Q212 140 212 178 Q212 216 180 216 Q168 212 168 192 Z"/>
        ${eye(112, 160, 10)}
        <circle cx="96" cy="196" r="10"/>
        <path class="l" d="M98 214 Q112 226 126 214"/>
      `,
    },
    {
      name: 'Tartaruga',
      svg: `
                <ellipse cx="100" cy="278" rx="30" ry="22"/><ellipse cx="262" cy="278" rx="30" ry="22"/>
        <ellipse cx="300" cy="238" rx="32" ry="18"/>
        <circle cx="332" cy="212" r="38"/>
        ${eye(342, 202, 9)}
        <path class="l" d="M328 228 Q345 238 360 224"/>
        <path d="M60 260 Q60 108 180 108 Q300 108 300 260 Z"/>
        ${clip('g', '<path d="M60 260 Q60 108 180 108 Q300 108 300 260 Z"/>', `
          <polygon points="${starPts(180, 192, 40, 40, 3, 0)}"/>
          <path class="l" d="M220 192 L330 192 M200 157 L250 60 M160 157 L110 60 M140 192 L30 192 M160 227 L120 300 M200 227 L240 300"/>`)}
        <path d="M48 260 L312 260 Q312 282 292 282 L68 282 Q48 282 48 260 Z"/>
      `,
    },
  ];

  // ---------------------------------------------------------------- MARE
  const mare = [
    {
      name: 'Pesce',
      svg: `
        <circle cx="62" cy="112" r="12"/><circle cx="82" cy="72" r="8"/><circle cx="54" cy="38" r="15"/>
        <polygon points="290,200 365,128 375,272"/>
        <path d="M140 132 Q180 58 245 132 Z"/>
        <path d="M168 268 Q200 322 232 266 Z"/>
        <ellipse cx="190" cy="200" rx="120" ry="80"/>
        ${clip('b', '<ellipse cx="190" cy="200" rx="120" ry="80"/>', `
          <path class="l" d="M178 100 Q150 200 178 300 M238 100 Q210 200 238 300"/>`)}
        <ellipse cx="190" cy="200" rx="120" ry="80" class="l"/>
        ${bigEye(115, 182, 18)}
        <path class="l" d="M76 218 Q90 228 102 220"/>
        ${waves(360, 10)}
      `,
    },
    {
      name: 'Balena',
      svg: `
        <path class="l" d="M180 110 Q170 70 140 60 M180 110 L180 45 M180 110 Q192 70 222 60"/>
        <path d="M300 215 Q330 180 330 140 Q355 128 388 145 Q362 160 348 175 Q376 186 386 216 Q350 210 315 242 Z"/>
        <path d="M50 230 Q50 115 185 115 Q305 115 320 220 Q310 300 185 300 Q50 300 50 230 Z"/>
        ${clip('w', '<path d="M50 230 Q50 115 185 115 Q305 115 320 220 Q310 300 185 300 Q50 300 50 230 Z"/>', `
          <path d="M30 252 Q185 215 340 246 L340 330 L30 330 Z"/>
          <path class="l" d="M110 240 L110 320 M160 232 L160 320 M210 232 L210 320 M260 236 L260 320"/>`)}
        <path class="l" d="M50 230 Q50 115 185 115 Q305 115 320 220 Q310 300 185 300 Q50 300 50 230 Z"/>
        ${eye(110, 192, 10)}
        <circle cx="140" cy="214" r="12"/>
        <path class="l" d="M66 232 Q86 246 112 236"/>
        ${waves(345, 12)}
      `,
    },
    {
      name: 'Polpo',
      svg: (() => {
        let t = '';
        const bend = [-28, 22, -22, 22, -22, 28];
        for (let i = 0; i < 6; i++) {
          const tx = 115 + i * 34;
          const bx = 200 + (i - 2.5) * 56;
          const mx = (tx + bx) / 2 + bend[i];
          t += `<path d="M${tx - 16} 180 Q${mx - 16} 280 ${bx - 13} 345 Q${bx} 364 ${bx + 13} 345 Q${mx + 16} 280 ${tx + 16} 180 Z"/>`;
        }
        return `${t}
          <ellipse cx="200" cy="160" rx="100" ry="95"/>
          <circle cx="200" cy="90" r="12"/><circle cx="150" cy="102" r="8"/><circle cx="250" cy="102" r="8"/>
          ${bigEye(165, 150, 20)}${bigEye(235, 150, 20)}
          <circle cx="138" cy="192" r="12"/><circle cx="262" cy="192" r="12"/>
          ${smile(200, 196, 20, 16)}`;
      })(),
    },
    {
      name: 'Granchio',
      svg: `
        <path class="l" d="M125 230 L62 208 L45 240 M120 252 L55 262 L45 292 M130 272 L78 302 L72 334"/>
        <path class="l" d="M275 230 L338 208 L355 240 M280 252 L345 262 L355 292 M270 272 L322 302 L328 334"/>
        <path class="l" d="M145 195 L102 142 M255 195 L298 142"/>
        <path d="M90 115 L103 79 A38 38 0 1 0 125.7 102 Z"/>
        <path d="M310 115 L297 79 A38 38 0 1 1 274.3 102 Z"/>
        <path class="l" d="M175 185 L165 145 M225 185 L235 145"/>
        <ellipse cx="200" cy="240" rx="102" ry="66"/>
        ${bigEye(165, 132, 16)}${bigEye(235, 132, 16)}
        <circle cx="150" cy="255" r="12"/><circle cx="250" cy="255" r="12"/>
        ${smile(200, 245, 24, 20)}
        ${ground(370, 6)}
      `,
    },
    {
      name: 'Stella marina',
      svg: `
        <polygon points="${starPts(200, 205, 168, 72)}"/>
        <circle cx="200" cy="92" r="9"/><circle cx="306" cy="170" r="9"/><circle cx="266" cy="296" r="9"/>
        <circle cx="134" cy="296" r="9"/><circle cx="94" cy="170" r="9"/>
        ${eye(176, 192, 10)}${eye(224, 192, 10)}
        <circle cx="160" cy="220" r="9"/><circle cx="240" cy="220" r="9"/>
        ${smile(200, 220, 18, 16)}
      `,
    },
    {
      name: 'Medusa',
      svg: `
        <path class="l" d="M120 200 Q100 240 120 275 Q140 305 118 345 M160 205 Q145 245 165 280 Q182 315 162 360 M200 205 Q185 250 205 290 Q222 325 200 370 M240 205 Q225 245 245 280 Q262 315 240 360 M280 200 Q262 240 282 275 Q300 305 280 345"/>
        <path d="M90 200 Q90 70 200 70 Q310 70 310 200 Q285 216 255 200 Q228 216 200 200 Q172 216 145 200 Q118 216 90 200 Z"/>
        <circle cx="150" cy="110" r="12"/><circle cx="255" cy="105" r="9"/><circle cx="200" cy="92" r="7"/>
        ${eye(170, 148, 10)}${eye(230, 148, 10)}
        <circle cx="145" cy="172" r="10"/><circle cx="255" cy="172" r="10"/>
        ${smile(200, 168, 16, 14)}
        <circle cx="330" cy="70" r="10"/><circle cx="350" cy="40" r="6"/>
      `,
    },
    {
      name: 'Barca a vela',
      svg: `
        <circle cx="70" cy="70" r="36"/>
        ${cloud(320, 70, 0.7)}
        <rect x="195" y="55" width="10" height="214" rx="3"/>
        <polygon points="205,56 248,66 205,80"/>
        <polygon points="214,74 214,250 328,250"/>
        <polygon points="186,92 186,250 84,250"/>
        <path d="M55 266 L345 266 L300 332 L100 332 Z"/>
        <circle cx="145" cy="296" r="11"/><circle cx="200" cy="296" r="11"/><circle cx="255" cy="296" r="11"/>
        ${waves(330, 14)}
      `,
    },
    {
      name: 'Conchiglia',
      svg: `
        <path d="M168 318 L232 318 L248 356 L152 356 Z"/>
        <path d="M200 332 L60 170 Q78 112 110 105 Q134 72 165 76 Q200 44 235 76 Q266 72 290 105 Q322 112 340 170 Z"/>
        ${clip('s', '<path d="M200 332 L60 170 Q78 112 110 105 Q134 72 165 76 Q200 44 235 76 Q266 72 290 105 Q322 112 340 170 Z"/>', `
          <path class="l" d="M200 332 L84 80 M200 332 L140 40 M200 332 L200 30 M200 332 L260 40 M200 332 L316 80"/>`)}
        <path class="l" d="M200 332 L60 170 Q78 112 110 105 Q134 72 165 76 Q200 44 235 76 Q266 72 290 105 Q322 112 340 170 Z"/>
        <circle cx="300" cy="320" r="22"/>
        ${smallStars([[70, 300, 22], [345, 60, 18], [60, 60, 14]])}
        ${ground(375, 6)}
      `,
    },
    {
      name: 'Faro',
      svg: `
        <polygon points="175,98 52,58 52,140"/><polygon points="225,98 348,58 348,140"/>
        <polygon points="152,345 248,345 228,140 172,140"/>
        ${clip('t', '<polygon points="152,345 248,345 228,140 172,140"/>', `
          <rect x="140" y="180" width="120" height="38"/><rect x="140" y="256" width="120" height="38"/>`)}
        <polygon points="152,345 248,345 228,140 172,140" class="l"/>
        <path d="M188 334 L188 306 Q200 292 212 306 L212 334 Z"/>
        <rect x="160" y="126" width="80" height="18" rx="4"/>
        <rect x="175" y="80" width="50" height="48" rx="4"/>
        <rect x="188" y="91" width="24" height="28" rx="4"/>
        <polygon points="164,84 236,84 200,46"/>
        <circle cx="200" cy="40" r="7"/>
        <path class="l" d="M290 32 Q300 22 310 32 Q320 22 330 32 M70 190 Q78 182 86 190 Q94 182 102 190"/>
        <path d="M40 385 Q52 342 110 346 Q148 322 190 340 Q232 322 272 340 Q326 334 350 385 Z"/>
        ${waves(372, 10)}
      `,
    },
    {
      name: 'Tesoro',
      svg: `
        ${ground(345, 10)}
        <path d="M80 200 L80 160 Q80 100 200 100 Q320 100 320 160 L320 200 Z"/>
        <rect x="80" y="200" width="240" height="140" rx="10"/>
        <rect x="116" y="212" width="26" height="128"/><rect x="258" y="212" width="26" height="128"/>
        <rect x="72" y="190" width="256" height="24" rx="6"/>
        <rect x="178" y="178" width="44" height="54" rx="9"/>
        <circle cx="200" cy="198" r="6" ${D}/><rect x="197" y="200" width="6" height="16" ${D}/>
        <polygon points="200,70 222,92 200,112 178,92" transform="translate(0 -6)"/>
        <circle cx="50" cy="365" r="22"/><circle cx="50" cy="365" r="12"/>
        <circle cx="350" cy="365" r="22"/><circle cx="350" cy="365" r="12"/>
        <circle cx="100" cy="378" r="16"/>
        ${smallStars([[55, 90, 22], [345, 85, 20], [300, 40, 12]])}
      `,
    },
  ];

  // ---------------------------------------------------------------- VEICOLI
  const veicoli = [
    {
      name: 'Macchina',
      svg: `
        <circle cx="340" cy="60" r="30"/>
        ${cloud(90, 70, 0.6)}
        <path d="M-10 308 L410 308 L410 410 L-10 410 Z"/>
        <rect x="40" y="350" width="50" height="10" rx="4"/><rect x="175" y="350" width="50" height="10" rx="4"/><rect x="310" y="350" width="50" height="10" rx="4"/>
        <path d="M45 275 L45 215 Q45 195 70 192 L115 190 L155 130 L265 130 L310 190 L345 195 Q365 200 365 225 L365 275 Z"/>
        <polygon points="128,190 163,145 205,145 205,190"/>
        <polygon points="220,190 220,145 258,145 290,190"/>
        <path class="l" d="M213 190 L213 268"/>
        <rect x="225" y="205" width="22" height="8" rx="4"/>
        <circle cx="352" cy="218" r="9"/><rect x="45" y="212" width="12" height="22" rx="3"/>
        ${wheel(120, 278, 38)}${wheel(295, 278, 38)}
      `,
    },
    {
      name: 'Camion',
      svg: `
        <path d="M-10 312 L410 312 L410 410 L-10 410 Z"/>
        <rect x="35" y="110" width="215" height="165" rx="6"/>
        <polygon points="${starPts(142, 190, 45, 20)}"/>
        <path d="M255 275 L255 150 L320 150 Q340 150 350 175 L372 215 L372 275 Z"/>
        <path d="M270 165 L318 165 Q330 165 337 180 L350 210 L270 210 Z"/>
        <circle cx="362" cy="238" r="8"/>
        <rect x="245" y="262" width="135" height="16" rx="5"/>
        ${wheel(90, 285, 33)}${wheel(190, 285, 33)}${wheel(318, 285, 33)}
      `,
    },
    {
      name: 'Autobus',
      svg: `
        <path d="M-10 315 L410 315 L410 410 L-10 410 Z"/>
        <rect x="30" y="110" width="340" height="175" rx="25"/>
        <rect x="50" y="132" width="55" height="55" rx="8"/><rect x="115" y="132" width="55" height="55" rx="8"/>
        <rect x="180" y="132" width="55" height="55" rx="8"/><rect x="245" y="132" width="55" height="55" rx="8"/>
        <rect x="315" y="132" width="40" height="68" rx="8"/>
        <rect x="30" y="210" width="280" height="22"/>
        <rect x="318" y="212" width="34" height="68" rx="4"/>
        <rect x="22" y="262" width="356" height="18" rx="8"/>
        ${wheel(95, 288, 32)}${wheel(275, 288, 32)}
      `,
    },
    {
      name: 'Treno',
      svg: `
        <circle cx="110" cy="85" r="22"/><circle cx="148" cy="55" r="17"/><circle cx="190" cy="34" r="13"/>
        ${ground(345, 0)}
        <rect x="-10" y="332" width="420" height="14"/>
        <path d="M90 172 L80 112 L132 112 L122 172 Z"/>
        <rect x="60" y="170" width="168" height="120" rx="10"/>
        <circle cx="170" cy="170" r="20"/>
        <rect x="60" y="210" width="168" height="16"/>
        <rect x="220" y="100" width="122" height="190" rx="8"/>
        <rect x="210" y="85" width="142" height="22" rx="6"/>
        <rect x="245" y="125" width="72" height="60" rx="6"/>
        <polygon points="60,262 22,302 60,302"/>
        ${wheel(100, 300, 30)}${wheel(172, 300, 30)}${wheel(282, 296, 36)}
        <rect x="100" y="295" width="182" height="10" rx="5"/>
      `,
    },
    {
      name: 'Aereo',
      svg: `
        ${cloud(90, 320, 0.8)}${cloud(320, 70, 0.7)}${cloud(330, 330, 0.5)}
        <polygon points="200,172 262,108 290,108 250,180"/>
        <polygon points="318,180 348,92 380,92 372,188"/>
        <path d="M40 205 Q40 168 92 168 L330 168 Q378 170 378 202 Q378 236 330 238 L92 238 Q40 238 40 205 Z"/>
        <path d="M48 200 Q55 180 88 178 L88 202 Z"/>
        <circle cx="130" cy="196" r="12"/><circle cx="175" cy="196" r="12"/><circle cx="220" cy="196" r="12"/><circle cx="265" cy="196" r="12"/>
        <polygon points="160,215 240,215 190,322 152,322"/>
      `,
    },
    {
      name: 'Elicottero',
      svg: `
        ${cloud(330, 330, 0.6)}${cloud(70, 340, 0.5)}
        <rect x="192" y="68" width="16" height="56"/>
        <rect x="55" y="58" width="290" height="14" rx="7"/>
        <polygon points="260,168 368,158 368,186 260,214"/>
        <circle cx="366" cy="172" r="26"/>
        <path class="l" d="M366 148 L366 196 M342 172 L390 172"/>
        <path class="l" d="M150 260 L140 300 M240 260 L250 300"/>
        <rect x="80" y="296" width="220" height="13" rx="6"/>
        <ellipse cx="190" cy="190" rx="105" ry="75"/>
        <path d="M108 180 Q118 136 180 130 L180 192 L108 192 Z"/>
        <rect x="200" y="140" width="45" height="52" rx="8"/>
      `,
    },
    {
      name: 'Trattore',
      svg: `
        <circle cx="300" cy="90" r="16"/><circle cx="325" cy="58" r="12"/>
        ${ground(325, 8)}
        <rect x="284" y="112" width="14" height="72" rx="4"/>
        <rect x="150" y="180" width="185" height="82" rx="8"/>
        <path class="l" d="M315 196 L315 246 M300 196 L300 246"/>
        <path d="M70 270 L70 96 L200 96 L200 270 Z"/>
        <rect x="90" y="114" width="92" height="78" rx="6"/>
        <rect x="58" y="80" width="155" height="20" rx="6"/>
        ${wheel(130, 265, 70, 28)}${wheel(302, 285, 45, 18)}
      `,
    },
    {
      name: 'Mongolfiera',
      svg: `
        ${cloud(70, 260, 0.6)}${cloud(340, 210, 0.55)}
        <path class="l" d="M318 60 Q328 50 338 60 Q348 50 358 60 M40 110 Q48 102 56 110 Q64 102 72 110"/>
        <path class="l" d="M172 262 L176 322 M228 262 L224 322"/>
        <path d="M165 250 Q90 190 90 140 Q90 36 200 36 Q310 36 310 140 Q310 190 235 250 Z"/>
        ${clip('m', '<path d="M165 250 Q90 190 90 140 Q90 36 200 36 Q310 36 310 140 Q310 190 235 250 Z"/>', `
          <path class="l" d="M200 30 L200 260 M200 32 Q115 140 178 258 M200 32 Q285 140 222 258"/>
          <path class="l" d="M80 140 Q200 170 320 140"/>`)}
        <path class="l" d="M165 250 Q90 190 90 140 Q90 36 200 36 Q310 36 310 140 Q310 190 235 250 Z"/>
        <rect x="170" y="246" width="60" height="18" rx="4"/>
        <rect x="165" y="320" width="70" height="52" rx="6"/>
        <path class="l" d="M165 338 L235 338 M165 354 L235 354"/>
      `,
    },
    {
      name: 'Bicicletta',
      svg: `
        ${ground(352, 6)}
        ${wheel(110, 280, 70, 10)}${wheel(300, 280, 70, 10)}
        <polygon points="110,280 185,280 270,182 160,182" fill="none"/>
        <path class="l" d="M185 280 L160 182 M270 182 L300 280 M160 182 L158 160 M270 182 L262 140 L292 134"/>
        <path d="M132 150 L186 150 Q192 160 176 163 L140 163 Q128 160 132 150 Z"/>
        <circle cx="185" cy="280" r="16"/>
        <rect x="170" y="300" width="30" height="9" rx="4"/>
      `,
    },
    {
      name: 'Sottomarino',
      svg: `
        <circle cx="300" cy="80" r="14"/><circle cx="325" cy="50" r="9"/><circle cx="80" cy="100" r="11"/>
        <path class="l" d="M240 114 L240 68 L272 68"/>
        <rect x="180" y="104" width="92" height="66" rx="12"/>
        <ellipse cx="364" cy="188" rx="12" ry="26"/><ellipse cx="364" cy="236" rx="12" ry="26"/>
        <polygon points="70,170 40,145 52,200"/>
        <ellipse cx="200" cy="212" rx="160" ry="72"/>
        ${bigEye(130, 212, 24)}
        <circle cx="200" cy="212" r="24"/><circle cx="200" cy="212" r="14"/>
        <circle cx="270" cy="212" r="24"/><circle cx="270" cy="212" r="14"/>
        <path class="l" d="M60 245 Q200 295 340 245"/>
        <path d="M70 340 Q90 320 110 340 Q90 360 70 340 Z M110 340 L125 328 L125 352 Z"/>
        ${ground(372, 8)}
      `,
    },
  ];

  // ---------------------------------------------------------------- GIARDINO
  const petals = (cx, cy, n, d, r) => {
    let s = '';
    for (let i = 0; i < n; i++) {
      const a = (i / n) * 2 * Math.PI - Math.PI / 2;
      s += `<circle cx="${f(cx + d * Math.cos(a))}" cy="${f(cy + d * Math.sin(a))}" r="${r}"/>`;
    }
    return s;
  };
  const rays = (cx, cy, n, r1, r2, w) => {
    let s = '';
    for (let i = 0; i < n; i++) {
      const a = (i / n) * 2 * Math.PI;
      const p = (rr, da) => f(cx + rr * Math.cos(a + da)) + ',' + f(cy + rr * Math.sin(a + da));
      s += `<polygon points="${p(r1, -w)} ${p(r2, 0)} ${p(r1, w)}"/>`;
    }
    return s;
  };

  const giardino = [
    {
      name: 'Fiore',
      svg: `
        ${ground(352, 10)}
        <rect x="192" y="190" width="16" height="170" rx="8"/>
        <path d="M200 305 Q130 262 112 300 Q148 335 200 318 Z"/>
        <path d="M200 272 Q270 228 290 262 Q256 302 200 288 Z"/>
        ${petals(200, 145, 7, 64, 42)}
        <circle cx="200" cy="145" r="42"/>
        ${eye(184, 136, 8)}${eye(216, 136, 8)}
        ${smile(200, 152, 15, 14)}
      `,
    },
    {
      name: 'Albero',
      svg: `
        ${ground(352, 10)}
        <path d="M168 362 L180 230 L220 230 L232 362 Q200 350 168 362 Z"/>
        <ellipse cx="200" cy="305" rx="10" ry="14"/>
        <path d="${scallop(200, 158, 112, 11, 14)}"/>
        <circle cx="150" cy="128" r="16"/><circle cx="240" cy="105" r="16"/><circle cx="262" cy="188" r="16"/>
        <circle cx="158" cy="205" r="16"/><circle cx="205" cy="160" r="16"/>
        <path class="l" d="M300 330 Q310 320 320 330 Q330 320 340 330"/>
        <circle cx="70" cy="335" r="12"/>${petals(70, 335, 5, 18, 10)}<circle cx="70" cy="335" r="9"/>
      `,
    },
    {
      name: 'Sole',
      svg: `
        ${rays(200, 200, 12, 100, 182, 0.2)}
        <circle cx="200" cy="200" r="112"/>
        ${eye(162, 182, 12)}${eye(238, 182, 12)}
        <circle cx="140" cy="225" r="15"/><circle cx="260" cy="225" r="15"/>
        <path d="M160 228 Q200 280 240 228 Z"/>
      `,
    },
    {
      name: 'Farfalla',
      svg: `
        <path class="l" d="M194 112 Q180 66 158 56 M206 112 Q220 66 242 56"/>
        <circle cx="156" cy="54" r="9"/><circle cx="244" cy="54" r="9"/>
        <ellipse cx="128" cy="150" rx="82" ry="64" transform="rotate(-25 128 150)"/>
        <ellipse cx="272" cy="150" rx="82" ry="64" transform="rotate(25 272 150)"/>
        <ellipse cx="145" cy="268" rx="60" ry="48" transform="rotate(25 145 268)"/>
        <ellipse cx="255" cy="268" rx="60" ry="48" transform="rotate(-25 255 268)"/>
        <circle cx="115" cy="140" r="26"/><circle cx="285" cy="140" r="26"/>
        <circle cx="140" cy="272" r="18"/><circle cx="260" cy="272" r="18"/>
        <circle cx="160" cy="190" r="9"/><circle cx="240" cy="190" r="9"/>
        <ellipse cx="200" cy="215" rx="18" ry="95"/>
        <circle cx="200" cy="118" r="23"/>
        ${eye(192, 115, 5)}${eye(208, 115, 5)}
      `,
    },
    {
      name: 'Fungo',
      svg: `
        ${ground(350, 10)}
        <path class="l" d="M60 350 L66 326 M74 350 L74 320 M88 350 L82 328 M320 350 L326 326 M334 350 L334 320 M348 350 L342 328"/>
        <path d="M160 230 Q148 330 164 356 L236 356 Q252 330 240 230 Z"/>
        ${eye(184, 290, 8)}${eye(216, 290, 8)}
        ${smile(200, 305, 12, 12)}
        <path d="M50 240 Q50 70 200 70 Q350 70 350 240 Q200 270 50 240 Z"/>
        <circle cx="128" cy="165" r="23"/><circle cx="200" cy="118" r="20"/><circle cx="272" cy="165" r="23"/>
        <circle cx="200" cy="200" r="18"/><circle cx="85" cy="215" r="10"/><circle cx="315" cy="215" r="10"/>
      `,
    },
    {
      name: 'Coccinella',
      svg: `
        <path class="l" d="M95 180 L50 160 M85 240 L38 240 M95 300 L50 322 M305 180 L350 160 M315 240 L362 240 M305 300 L350 322"/>
        <path class="l" d="M180 66 Q170 36 150 30 M220 66 Q230 36 250 30"/>
        <circle cx="148" cy="28" r="9"/><circle cx="252" cy="28" r="9"/>
        <circle cx="200" cy="105" r="50"/>
        ${eye(182, 90, 8)}${eye(218, 90, 8)}
        <circle cx="200" cy="232" r="120"/>
        <path class="l" d="M200 112 L200 352"/>
        <circle cx="150" cy="182" r="22"/><circle cx="250" cy="182" r="22"/>
        <circle cx="138" cy="262" r="20"/><circle cx="262" cy="262" r="20"/>
        <circle cx="172" cy="322" r="15"/><circle cx="228" cy="322" r="15"/>
      `,
    },
    {
      name: 'Casa',
      svg: `
        <circle cx="345" cy="55" r="30"/>
        <circle cx="285" cy="50" r="12"/><circle cx="300" cy="25" r="9"/>
        ${ground(350, 8)}
        <rect x="256" y="76" width="36" height="90"/>
        <rect x="90" y="190" width="220" height="165"/>
        <polygon points="68,198 200,80 332,198"/>
        <circle cx="200" cy="155" r="18"/>
        <path d="M175 355 L175 275 Q200 250 225 275 L225 355 Z"/>
        <circle cx="214" cy="315" r="5" ${D}/>
        <rect x="110" y="220" width="50" height="50" rx="4"/><path class="l" d="M135 220 L135 270 M110 245 L160 245"/>
        <rect x="240" y="220" width="50" height="50" rx="4"/><path class="l" d="M265 220 L265 270 M240 245 L290 245"/>
      `,
    },
    {
      name: 'Arcobaleno',
      svg: `
        ${[170, 145, 120, 95, 70].map((r) => `<path d="M${200 - r} 300 A${r} ${r} 0 0 1 ${200 + r} 300 Z"/>`).join('')}
        ${cloud(50, 300, 0.85)}${cloud(350, 300, 0.85)}
        ${rays(340, 62, 10, 34, 54, 0.22)}<circle cx="340" cy="62" r="34"/>
        <path class="l" d="M60 70 Q70 60 80 70 Q90 60 100 70 M120 110 Q128 102 136 110 Q144 102 152 110"/>
        ${ground(370, 6)}
        ${petals(110, 362, 5, 13, 8)}<circle cx="110" cy="362" r="8"/>
        ${petals(290, 364, 5, 13, 8)}<circle cx="290" cy="364" r="8"/>
      `,
    },
    {
      name: 'Lumaca',
      svg: `
        ${ground(345, 6)}
        <path class="l" d="M92 224 L76 172 M114 224 L126 172"/>
        <circle cx="75" cy="166" r="11"/><circle cx="127" cy="166" r="11"/>
        <path d="M70 342 L70 262 Q70 220 102 220 Q134 220 134 262 L134 300 L340 300 Q372 306 360 342 Z"/>
        ${eye(90, 248, 7)}${eye(114, 248, 7)}
        ${smile(102, 270, 12, 10)}
        <circle cx="242" cy="214" r="95"/>
        <path class="l" d="M242 214 A15 15 0 0 1 272 214 A30 30 0 0 1 212 214 A45 45 0 0 1 302 214 A60 60 0 0 1 182 214 A75 75 0 0 1 332 214"/>
        ${petals(330, 80, 5, 20, 12)}<circle cx="330" cy="80" r="12"/>
      `,
    },
    {
      name: 'Ape',
      svg: `
        ${ground(360, 8)}
        ${petals(320, 330, 5, 18, 11)}<circle cx="320" cy="330" r="11"/>
        <ellipse cx="205" cy="118" rx="42" ry="62" transform="rotate(-20 205 118)"/>
        <ellipse cx="282" cy="118" rx="42" ry="62" transform="rotate(20 282 118)"/>
        <polygon points="330,212 370,222 330,234"/>
        <ellipse cx="240" cy="222" rx="100" ry="76"/>
        ${clip('a', '<ellipse cx="240" cy="222" rx="100" ry="76"/>', `
          <rect x="190" y="130" width="32" height="190"/><rect x="262" y="130" width="32" height="190"/>`)}
        <ellipse cx="240" cy="222" rx="100" ry="76" class="l"/>
        <path class="l" d="M88 162 Q72 118 52 108 M118 158 Q126 112 146 100"/>
        <circle cx="50" cy="104" r="10"/><circle cx="148" cy="96" r="10"/>
        <circle cx="104" cy="214" r="62"/>
        ${eye(86, 200, 9)}${eye(122, 200, 9)}
        <circle cx="70" cy="228" r="10"/><circle cx="138" cy="228" r="10"/>
        ${smile(104, 228, 16, 14)}
      `,
    },
  ];

  // ---------------------------------------------------------------- SPAZIO
  const spazio = [
    {
      name: 'Razzo',
      svg: `
        ${smallStars([[60, 70, 22], [340, 90, 18], [70, 220, 14], [330, 230, 24], [60, 350, 16], [340, 350, 14]])}
        <path d="M162 314 Q168 362 200 390 Q232 362 238 314 Z"/>
        <path d="M182 314 Q188 346 200 362 Q212 346 218 314 Z"/>
        <path d="M152 228 L95 298 L100 322 L156 292 Z"/>
        <path d="M248 228 L305 298 L300 322 L244 292 Z"/>
        <rect x="165" y="298" width="70" height="20" rx="4"/>
        <path d="M150 302 L150 150 Q150 72 200 30 Q250 72 250 150 L250 302 Z"/>
        ${clip('r', '<path d="M150 302 L150 150 Q150 72 200 30 Q250 72 250 150 L250 302 Z"/>', `
          <path class="l" d="M140 98 L260 98 M140 262 L260 262"/>`)}
        <path class="l" d="M150 302 L150 150 Q150 72 200 30 Q250 72 250 150 L250 302 Z"/>
        <circle cx="200" cy="168" r="32"/><circle cx="200" cy="168" r="20"/>
        <rect x="193" y="230" width="14" height="88" rx="7"/>
      `,
    },
    {
      name: 'Saturno',
      svg: `
        ${smallStars([[50, 50, 20], [350, 60, 14], [60, 340, 16], [345, 345, 22], [330, 150, 10]])}
        <circle cx="80" cy="150" r="22"/>
        <path fill-rule="evenodd" transform="rotate(-15 200 200)" d="${ellPath(200, 200, 175, 48)} ${ellPath(200, 200, 125, 26)}"/>
        <circle cx="200" cy="200" r="92"/>
        ${clip('p', '<circle cx="200" cy="200" r="92"/>', `
          <path class="l" d="M100 150 Q200 130 300 150 M100 250 Q200 232 300 250"/>`)}
        <circle cx="200" cy="200" r="92" class="l"/>
        <clipPath id="front"><rect x="0" y="200" width="400" height="200"/></clipPath>
        <g transform="rotate(-15 200 200)"><g clip-path="url(#front)">
          <path fill-rule="evenodd" d="${ellPath(200, 200, 175, 48)} ${ellPath(200, 200, 125, 26)}"/>
        </g></g>
        ${eye(172, 172, 9)}${eye(228, 172, 9)}
        ${smile(200, 190, 14, 12)}
      `,
    },
    {
      name: 'Luna',
      svg: `
        ${star(300, 110, 40, 18)}${star(330, 240, 28, 13)}${star(270, 330, 34, 15)}${star(355, 40, 14, 6)}
        <path d="M250 50 A150 150 0 0 0 250 350 A220 220 0 0 1 250 50 Z"/>
        <circle cx="175" cy="100" r="12"/><circle cx="155" cy="282" r="13"/><circle cx="120" cy="240" r="8"/>
        <path class="l" d="M132 176 Q148 190 164 176"/>
        <circle cx="150" cy="212" r="11"/>
        <path class="l" d="M120 212 Q130 222 140 214"/>
        <circle cx="70" cy="60" r="6"/><circle cx="60" cy="350" r="5"/>
      `,
    },
    {
      name: 'Disco volante',
      svg: `
        ${smallStars([[50, 50, 18], [350, 50, 22], [40, 200, 12], [360, 190, 14]])}
        <polygon points="165,240 235,240 310,385 90,385"/>
        <ellipse cx="200" cy="232" rx="70" ry="20"/>
        <path d="M132 192 Q132 108 200 108 Q268 108 268 192 Z"/>
        <path class="l" d="M180 112 L168 80 M220 112 L232 80"/>
        <circle cx="166" cy="76" r="8"/><circle cx="234" cy="76" r="8"/>
        <circle cx="200" cy="155" r="36"/>
        ${eye(188, 150, 7)}${eye(212, 150, 7)}
        ${smile(200, 164, 10, 9)}
        <ellipse cx="200" cy="200" rx="152" ry="45"/>
        <circle cx="105" cy="206" r="12"/><circle cx="155" cy="216" r="12"/><circle cx="200" cy="219" r="12"/><circle cx="245" cy="216" r="12"/><circle cx="295" cy="206" r="12"/>
      `,
    },
    {
      name: 'Alieno',
      svg: `
        ${smallStars([[50, 60, 16], [350, 60, 16], [45, 250, 12], [355, 250, 12]])}
        <path class="l" d="M160 96 L128 44 M240 96 L272 44"/>
        <circle cx="128" cy="40" r="14"/><circle cx="272" cy="40" r="14"/>
        <ellipse cx="110" cy="300" rx="22" ry="45" transform="rotate(30 110 300)"/>
        <ellipse cx="290" cy="300" rx="22" ry="45" transform="rotate(-30 290 300)"/>
        <ellipse cx="165" cy="364" rx="32" ry="15"/><ellipse cx="235" cy="364" rx="32" ry="15"/>
        <path d="M142 264 Q140 232 200 232 Q260 232 258 264 L270 360 L130 360 Z"/>
        <circle cx="200" cy="305" r="18"/>
        <ellipse cx="200" cy="158" rx="102" ry="86"/>
        <circle cx="136" cy="175" r="10"/><circle cx="264" cy="175" r="10"/>
        ${bigEye(150, 145, 22)}${bigEye(200, 120, 22)}${bigEye(250, 145, 22)}
        <path d="M165 198 Q200 232 235 198 Z"/>
      `,
    },
    {
      name: 'Robot',
      svg: `
        <path class="l" d="M200 92 L200 60"/>
        <circle cx="200" cy="50" r="13"/>
        <rect x="104" y="124" width="24" height="42" rx="6"/><rect x="272" y="124" width="24" height="42" rx="6"/>
        <rect x="125" y="90" width="150" height="110" rx="16"/>
        ${bigEye(165, 135, 18)}${bigEye(235, 135, 18)}
        <rect x="160" y="166" width="80" height="22" rx="6"/>
        <path class="l" d="M180 166 L180 188 M200 166 L200 188 M220 166 L220 188"/>
        <rect x="185" y="198" width="30" height="18"/>
        <rect x="140" y="335" width="42" height="50" rx="8"/><rect x="218" y="335" width="42" height="50" rx="8"/>
        <rect x="74" y="225" width="42" height="100" rx="16"/><rect x="284" y="225" width="42" height="100" rx="16"/>
        <circle cx="95" cy="335" r="20"/><circle cx="305" cy="335" r="20"/>
        <rect x="110" y="212" width="180" height="130" rx="16"/>
        <rect x="142" y="234" width="116" height="62" rx="8"/>
        <circle cx="170" cy="265" r="12"/><circle cx="200" cy="265" r="12"/><circle cx="230" cy="265" r="12"/>
        <path d="M200 330 Q180 312 188 306 Q196 300 200 310 Q204 300 212 306 Q220 312 200 330 Z" transform="translate(0 -10)"/>
      `,
    },
    {
      name: 'Astronauta',
      svg: `
        ${smallStars([[50, 50, 18], [355, 60, 14], [45, 360, 14], [355, 350, 20]])}
        <rect x="100" y="190" width="200" height="140" rx="20"/>
        <rect x="150" y="300" width="45" height="66" rx="14"/><rect x="205" y="300" width="45" height="66" rx="14"/>
        <rect x="140" y="355" width="60" height="30" rx="12"/><rect x="200" y="355" width="60" height="30" rx="12"/>
        <rect x="84" y="210" width="50" height="92" rx="22"/><rect x="266" y="210" width="50" height="92" rx="22"/>
        <circle cx="109" cy="306" r="22"/><circle cx="291" cy="306" r="22"/>
        <rect x="130" y="200" width="140" height="122" rx="30"/>
        <rect x="165" y="232" width="70" height="46" rx="8"/>
        <circle cx="185" cy="255" r="9"/><circle cx="215" cy="255" r="9"/>
        <circle cx="200" cy="138" r="86"/>
        <ellipse cx="200" cy="142" rx="62" ry="50"/>
        <path class="l" d="M162 118 Q172 102 190 100"/>
      `,
    },
    {
      name: 'Stelle',
      svg: `
        ${star(72, 72, 42, 19)}${star(330, 80, 36, 16)}${star(70, 320, 36, 16)}${star(334, 322, 46, 21)}
        ${star(52, 200, 20, 9)}${star(350, 200, 22, 10)}${star(200, 365, 22, 10)}
        <polygon points="${starPts(205, 205, 132, 60)}"/>
        ${eye(184, 196, 10)}${eye(226, 196, 10)}
        <circle cx="166" cy="224" r="10"/><circle cx="244" cy="224" r="10"/>
        ${smile(205, 222, 16, 14)}
      `,
    },
    {
      name: 'Terra',
      svg: `
        ${smallStars([[40, 40, 16], [360, 140, 12], [40, 330, 14], [210, 380, 10]])}
        <circle cx="345" cy="62" r="32"/>
        ${eye(336, 56, 5)}${eye(354, 56, 5)}${smile(345, 70, 8, 7)}
        <circle cx="190" cy="210" r="140"/>
        ${clip('e', '<circle cx="190" cy="210" r="140"/>', `
          <path d="M100 110 Q150 80 180 110 Q192 150 150 162 Q130 202 90 192 Q50 160 100 110 Z"/>
          <path d="M220 220 Q280 200 310 240 Q330 300 260 330 Q220 310 230 280 Q200 250 220 220 Z"/>
          <path d="M230 80 Q280 66 300 100 Q280 124 250 114 Z"/>
          <path d="M60 260 Q100 250 130 290 Q130 330 90 330 Z"/>`)}
        <circle cx="190" cy="210" r="140" class="l"/>
      `,
    },
    {
      name: 'Cometa',
      svg: `
        ${smallStars([[340, 330, 22], [60, 60, 16], [360, 40, 10], [220, 330, 12]])}
        <circle cx="120" cy="140" r="8"/><circle cx="320" cy="250" r="6"/>
        <path d="M236 92 Q100 120 36 320 Q150 220 304 178 Z"/>
        ${clip('c', '<path d="M236 92 Q100 120 36 320 Q150 220 304 178 Z"/>', `
          <path class="l" d="M262 122 Q120 160 36 320 M286 152 Q140 190 36 320"/>`)}
        <path class="l" d="M236 92 Q100 120 36 320 Q150 220 304 178 Z"/>
        <polygon points="${starPts(282, 128, 72, 33)}"/>
        ${eye(268, 124, 8)}${eye(296, 124, 8)}
        ${smile(282, 138, 10, 10)}
      `,
    },
  ];

  // ---------------------------------------------------------------- ICONE DEI TEMI
  // Illustrazioni a colori (riquadro 120x120) nello stesso stile dei disegni.
  const iconWrap = (inner) =>
    `<svg viewBox="0 0 120 120" aria-hidden="true"><g stroke="${INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">${inner}</g></svg>`;
  const dotEye = (x, y, r = 5) =>
    `<circle cx="${x}" cy="${y}" r="${r}" fill="${INK}" stroke="none"/><circle cx="${x - r * 0.35}" cy="${y - r * 0.35}" r="${r * 0.38}" fill="#fff" stroke="none"/>`;
  const sparkle = (x, y, r, c = '#FFC83D') =>
    `<path d="M${x} ${y - r} Q${x + r * 0.18} ${y - r * 0.18} ${x + r} ${y} Q${x + r * 0.18} ${y + r * 0.18} ${x} ${y + r} Q${x - r * 0.18} ${y + r * 0.18} ${x - r} ${y} Q${x - r * 0.18} ${y - r * 0.18} ${x} ${y - r} Z" fill="${c}" stroke="none"/>`;

  const ICONS = {
    animali: iconWrap(`
      <path d="M22 56 L25 14 L52 33 Z" fill="#FF9F43"/><path d="M98 56 L95 14 L68 33 Z" fill="#FF9F43"/>
      <path d="M30 40 L32 25 L43 33 Z" fill="#FFB8CF" stroke="none"/><path d="M90 40 L88 25 L77 33 Z" fill="#FFB8CF" stroke="none"/>
      <ellipse cx="60" cy="66" rx="41" ry="37" fill="#FF9F43"/>
      <path d="M53 31 L55 42 M60 30 V43 M67 31 L65 42" fill="none" stroke="#D9731C"/>
      <ellipse cx="60" cy="81" rx="19" ry="13" fill="#FFF4E4"/>
      ${dotEye(44, 62, 6)}${dotEye(76, 62, 6)}
      <circle cx="34" cy="78" r="6" fill="#FF8FB1" stroke="none" opacity=".75"/><circle cx="86" cy="78" r="6" fill="#FF8FB1" stroke="none" opacity=".75"/>
      <path d="M54 74 H66 L60 81 Z" fill="#FF6B8B" stroke-width="3"/>
      <path d="M60 81 Q57 88 51 86 M60 81 Q63 88 69 86" fill="none" stroke-width="3"/>
      <path d="M28 73 L12 69 M28 81 L13 85 M92 73 L108 69 M92 81 L107 85" fill="none" stroke-width="3"/>`),
    mare: iconWrap(`
      <circle cx="20" cy="34" r="6" fill="#DFF5FF"/><circle cx="30" cy="18" r="4" fill="#DFF5FF"/>
      <path d="M84 60 L110 36 Q115 60 110 84 Z" fill="#FF8A3D"/>
      <path d="M42 37 Q58 12 80 38 Z" fill="#FF8A3D"/>
      <path d="M50 83 Q60 102 74 82 Z" fill="#FF8A3D"/>
      <ellipse cx="57" cy="60" rx="39" ry="28" fill="#FFC83D"/>
      <path d="M52 33 Q44 60 52 87 L63 87 Q55 60 63 33 Z" fill="#fff" stroke-width="3"/>
      <path d="M74 36 Q67 60 74 84 L81 80 Q75 60 81 40 Z" fill="#fff" stroke-width="3"/>
      <ellipse cx="57" cy="60" rx="39" ry="28" fill="none"/>
      <circle cx="34" cy="54" r="8" fill="#fff"/>${dotEye(34, 55, 4.2)}
      <path d="M21 67 Q27 73 33 69" fill="none" stroke-width="3"/>
      <path d="M8 104 Q20 96 32 104 Q44 112 56 104 Q68 96 80 104 Q92 112 104 104" fill="none" stroke="#7FD3F7" stroke-width="5"/>`),
    veicoli: iconWrap(`
      <ellipse cx="60" cy="97" rx="48" ry="5" fill="${INK}" opacity=".12" stroke="none"/>
      <path d="M12 84 V67 Q12 57 24 56 L35 55 L47 37 Q49 34 53 34 H79 Q83 34 85 37 L96 55 L105 57 Q110 59 110 67 V84 Z" fill="#FF5E62"/>
      <path d="M42 55 L52 42 H63 V55 Z" fill="#BFEAFF"/><path d="M69 55 V42 H80 L89 55 Z" fill="#BFEAFF"/>
      <path d="M66 58 V78" fill="none" stroke-width="3"/>
      <rect x="71" y="62" width="9" height="4" rx="2" fill="#fff" stroke-width="2.5"/>
      <circle cx="104" cy="67" r="3.5" fill="#FFE98A" stroke-width="2.5"/>
      <path d="M12 66 H18 V74 H12" fill="#FFB8CF" stroke-width="2.5"/>
      <circle cx="35" cy="85" r="12" fill="${INK}"/><circle cx="35" cy="85" r="5" fill="#C9CCD6" stroke="none"/>
      <circle cx="86" cy="85" r="12" fill="${INK}"/><circle cx="86" cy="85" r="5" fill="#C9CCD6" stroke="none"/>
      `),
    giardino: iconWrap(`
      <rect x="56" y="66" width="8" height="46" rx="4" fill="#4CC36A"/>
      <path d="M60 100 Q42 80 28 90 Q40 108 60 104 Z" fill="#4CC36A"/>
      <path d="M60 90 Q78 70 92 80 Q82 98 60 94 Z" fill="#4CC36A"/>
      ${[0, 1, 2, 3, 4, 5].map((i) => {
        const a = (i / 6) * 2 * Math.PI - Math.PI / 2;
        return `<circle cx="${f(60 + 23 * Math.cos(a))}" cy="${f(46 + 23 * Math.sin(a))}" r="15" fill="${i % 2 ? '#FFB8CF' : '#FF7FB0'}"/>`;
      }).join('')}
      <circle cx="60" cy="46" r="16" fill="#FFC83D"/>
      ${dotEye(54, 43, 3)}${dotEye(66, 43, 3)}
      <path d="M54 50 Q60 56 66 50" fill="none" stroke-width="3"/>
      ${sparkle(102, 22, 8)}${sparkle(18, 60, 6, '#7FD3F7')}`),
    spazio: iconWrap(`
      ${sparkle(18, 22, 8)}${sparkle(102, 92, 7)}${sparkle(98, 20, 5, '#FFB8CF')}${sparkle(20, 96, 5, '#7FD3F7')}
      <g transform="rotate(38 60 60)">
        <path d="M50 88 Q52 106 60 116 Q68 106 70 88 Z" fill="#FF8A3D"/>
        <path d="M55 89 Q57 100 60 106 Q63 100 65 89 Z" fill="#FFE98A" stroke="none"/>
        <path d="M45 66 L30 84 L31 93 L46 86 Z" fill="#FF5E62"/>
        <path d="M75 66 L90 84 L89 93 L74 86 Z" fill="#FF5E62"/>
        <rect x="50" y="85" width="20" height="7" rx="2" fill="#A7A9B4"/>
        <path d="M44 88 V46 Q44 24 60 8 Q76 24 76 46 V88 Z" fill="#F4F1FF"/>
        <path d="M48.5 30 Q52 17 60 8 Q68 17 71.5 30 Z" fill="#FF5E62"/>
        <path d="M44 88 V46 Q44 24 60 8 Q76 24 76 46 V88 Z" fill="none"/>
        <circle cx="60" cy="52" r="10" fill="#7FD3F7"/>
        <path d="M55 49 Q57 45 61 45" fill="none" stroke="#fff" stroke-width="3"/>
        <path d="M60 70 V88" fill="none" stroke-width="3"/>
      </g>`),
  };

  const THEMES = [
    { id: 'animali', name: 'Animali', color: '#FF9F43', drawings: animali },
    { id: 'mare', name: 'Mare', color: '#2EB6E8', drawings: mare },
    { id: 'veicoli', name: 'Veicoli', color: '#FF5E62', drawings: veicoli },
    { id: 'giardino', name: 'Giardino', color: '#4CC36A', drawings: giardino },
    { id: 'spazio', name: 'Spazio', color: '#7C5CFF', drawings: spazio },
  ];
  THEMES.forEach((t) => { t.icon = ICONS[t.id]; });

  const buildSvg = (inner, size = 800) =>
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="${size}" height="${size}">` +
    `<style>.l{fill:none}</style>` +
    `<g fill="#fff" stroke="${INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">${inner}</g></svg>`;

  window.SECCHIELLO_THEMES = THEMES;
  window.SECCHIELLO_BUILD_SVG = buildSvg;
})();
