/*
 * Il Secchiello Magico - logica dell'app.
 * Un solo strumento: il secchiello. Si sceglie un colore e si tocca una zona.
 */
(function () {
  'use strict';

  const THEMES = window.SECCHIELLO_THEMES;
  const buildSvg = window.SECCHIELLO_BUILD_SVG;
  const SIZE = 800;
  const N = SIZE * SIZE;
  const STORE = 'secchiello:v1:';
  const MAX_UNDO = 30;

  const PALETTE = [
    '#FF4D4D', '#FF8A3D', '#FFC83D', '#9BD94A', '#3DBE6B', '#1FA38A', '#7FD3F7', '#2F8CFF', '#7C5CFF',
    '#FF5FA8', '#FFB8CF', '#F5C9A0', '#B97A4A', '#7A4B2A', '#A7A9B4', '#2E2A3B', '#FFFFFF', 'rainbow',
  ];
  const NAMES = [
    'Rosso', 'Arancione', 'Giallo', 'Verde chiaro', 'Verde', 'Verde acqua', 'Azzurro', 'Blu', 'Viola',
    'Fucsia', 'Rosa', 'Pesca', 'Nocciola', 'Marrone', 'Grigio', 'Nero', 'Bianco', 'Arcobaleno',
  ];
  const INK = [46, 42, 59];
  // Note (scala pentatonica) suonate quando si sceglie un colore
  const NOTES = [523, 587, 659, 784, 880, 1047, 1175, 1319, 1568];

  const $ = (s) => document.querySelector(s);
  const screens = { home: $('#home'), gallery: $('#gallery'), paint: $('#paint') };
  const colorCanvas = $('#color-layer');
  const lineCanvas = $('#line-layer');
  const cctx = colorCanvas.getContext('2d', { willReadFrequently: true });
  const lctx = lineCanvas.getContext('2d', { willReadFrequently: true });
  const board = $('#board');
  const loading = $('#loading');
  const fx = $('#fx');

  const state = {
    theme: 0,
    drawing: 0,
    color: PALETTE[0],
    boundary: new Uint8Array(N),
    undo: [],
    anim: null,
    loadToken: 0,
    muted: storageGet('muted') === '1',
  };

  // ------------------------------------------------------------ storage
  function storageGet(k) {
    try { return localStorage.getItem(STORE + k); } catch (e) { return null; }
  }
  function storageSet(k, v) {
    try { localStorage.setItem(STORE + k, v); return true; } catch (e) { return false; }
  }
  function storageDel(k) {
    try { localStorage.removeItem(STORE + k); } catch (e) { /* ignora */ }
  }
  const keyOf = (t, i) => `${THEMES[t].id}:${i}`;

  // ------------------------------------------------------------ suoni
  let audio = null;
  function tone(freq, dur = 0.18, type = 'sine', vol = 0.22, slide = 1.6) {
    if (state.muted) return;
    try {
      audio = audio || new (window.AudioContext || window.webkitAudioContext)();
      if (audio.state === 'suspended') audio.resume();
      const t = audio.currentTime;
      const o = audio.createOscillator();
      const g = audio.createGain();
      o.type = type;
      o.frequency.setValueAtTime(freq, t);
      o.frequency.exponentialRampToValueAtTime(freq * slide, t + dur * 0.6);
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(vol, t + 0.015);
      g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(g).connect(audio.destination);
      o.start(t);
      o.stop(t + dur + 0.02);
    } catch (e) { /* audio non disponibile */ }
  }
  const sfx = {
    pick: (i) => tone(NOTES[i % NOTES.length], 0.22, 'triangle', 0.2, 1.0),
    fill: () => { tone(320, 0.25, 'sine', 0.28, 2.2); setTimeout(() => tone(640, 0.15, 'sine', 0.12, 1.5), 70); },
    tap: () => tone(500, 0.08, 'triangle', 0.12, 1.2),
    undo: () => tone(500, 0.2, 'sine', 0.18, 0.5),
    tada: () => [523, 659, 784, 1047].forEach((n, i) => setTimeout(() => tone(n, 0.3, 'triangle', 0.2, 1.0), i * 110)),
  };

  // ------------------------------------------------------------ navigazione
  function show(name) {
    for (const k in screens) screens[k].hidden = k !== name;
    window.scrollTo(0, 0);
  }

  function route() {
    if (!screens.paint.hidden && loading.classList.contains('done')) {
      finishAnim();
      saveProgress(state.theme, state.drawing);
    }
    const parts = location.hash.replace(/^#\/?/, '').split('/').filter(Boolean);
    const t = parseInt(parts[0], 10);
    const i = parseInt(parts[1], 10);
    if (parts.length >= 1 && THEMES[t]) {
      state.theme = t;
      if (parts.length >= 2 && THEMES[t].drawings[i]) {
        openDrawing(t, i);
        show('paint');
      } else {
        renderGallery(t);
        show('gallery');
      }
    } else {
      renderHome();
      show('home');
    }
  }
  const go = (hash) => {
    if (location.hash === hash) route();
    else location.hash = hash;
  };

  // ------------------------------------------------------------ home
  function svgUrl(inner) {
    return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(buildSvg(inner, 400));
  }

  function renderHome() {
    const wrap = $('#themes');
    wrap.innerHTML = '';
    THEMES.forEach((th, t) => {
      const b = document.createElement('button');
      b.className = 'theme-card';
      b.style.setProperty('--theme', th.color);
      b.style.setProperty('--i', t);
      b.setAttribute('aria-label', th.name);
      const done = th.drawings.filter((_, i) => isColored(t, i)).length;
      b.innerHTML = `<span class="theme-art">${th.icon}</span>` +
        `<span class="meta"><span class="label">${th.name}</span>` +
        `<span class="progress" style="--p:${(done / th.drawings.length) * 100}%"><b></b></span></span>`;
      b.addEventListener('click', () => { sfx.tap(); go(`#/${t}`); });
      wrap.appendChild(b);
    });
    updateSoundBtn();
  }

  function updateSoundBtn() {
    const use = document.querySelector('.sound-btn use');
    use.setAttribute('href', state.muted ? '#i-sound-off' : '#i-sound-on');
  }

  const isColored = (t, i) => !!storageGet(keyOf(t, i) + ':thumb');

  // ------------------------------------------------------------ galleria
  function renderGallery(t) {
    const th = THEMES[t];
    screens.gallery.style.setProperty('--theme', th.color);
    $('#gallery-title').textContent = th.name;
    $('#gallery-icon').innerHTML = th.icon;
    const done = th.drawings.filter((_, i) => isColored(t, i)).length;
    $('#gallery-progress').innerHTML = `<svg viewBox="0 0 24 24"><use href="#i-star"/></svg><span>${done}/${th.drawings.length}</span>`;
    const wrap = $('#drawings');
    wrap.innerHTML = '';
    th.drawings.forEach((d, i) => {
      const b = document.createElement('button');
      b.className = 'drawing-card';
      b.style.setProperty('--i', i);
      b.setAttribute('aria-label', d.name);
      const thumb = storageGet(keyOf(t, i) + ':thumb');
      const frame = document.createElement('span');
      frame.className = 'thumb';
      const img = new Image();
      img.alt = '';
      img.draggable = false;
      img.src = thumb || svgUrl(d.svg);
      frame.appendChild(img);
      b.appendChild(frame);
      const name = document.createElement('span');
      name.className = 'name';
      name.textContent = d.name;
      b.appendChild(name);
      if (thumb) b.insertAdjacentHTML('beforeend', '<span class="badge"><svg viewBox="0 0 24 24"><use href="#i-star"/></svg></span>');
      b.addEventListener('click', () => { sfx.tap(); go(`#/${t}/${i}`); });
      wrap.appendChild(b);
    });
  }

  // ------------------------------------------------------------ tavolozza
  function renderPalette() {
    const wrap = $('#palette');
    wrap.innerHTML = '';
    PALETTE.forEach((c, i) => {
      const b = document.createElement('button');
      b.className = 'swatch' + (c === 'rainbow' ? ' rainbow' : '') + (isLight(c) ? ' light' : '');
      if (c !== 'rainbow') b.style.setProperty('--c', c);
      b.setAttribute('role', 'radio');
      b.setAttribute('aria-label', NAMES[i]);
      b.addEventListener('click', () => selectColor(c, i));
      wrap.appendChild(b);
    });
    selectColor(state.color, -1, true);
  }

  function isLight(c) {
    if (c === 'rainbow') return false;
    const [r, g, b] = hexToRgb(c);
    return 0.299 * r + 0.587 * g + 0.114 * b > 240;
  }

  function selectColor(c, i, silent) {
    state.color = c;
    document.querySelectorAll('.swatch').forEach((el, k) => el.setAttribute('aria-checked', PALETTE[k] === c ? 'true' : 'false'));
    $('.current').style.setProperty('--paint', c === 'rainbow' ? 'url(#g-rainbow)' : c);
    const cur = $('.current');
    cur.classList.remove('bump');
    void cur.offsetWidth;
    cur.classList.add('bump');
    if (!silent) sfx.pick(i);
  }

  // ------------------------------------------------------------ caricamento disegno
  function loadImage(src) {
    return new Promise((res, rej) => {
      const img = new Image();
      img.onload = () => res(img);
      img.onerror = rej;
      img.src = src;
    });
  }

  async function openDrawing(t, i) {
    finishAnim();
    const token = ++state.loadToken;
    state.theme = t;
    state.drawing = i;
    state.undo = [];
    loading.classList.remove('done');
    screens.paint.style.setProperty('--theme', THEMES[t].color);

    const d = THEMES[t].drawings[i];
    const img = await loadImage('data:image/svg+xml;charset=utf-8,' + encodeURIComponent(buildSvg(d.svg, SIZE)));
    if (token !== state.loadToken) return;

    // Livello delle linee: le parti scure diventano bordi, il resto trasparente.
    lctx.clearRect(0, 0, SIZE, SIZE);
    lctx.drawImage(img, 0, 0, SIZE, SIZE);
    const data = lctx.getImageData(0, 0, SIZE, SIZE);
    const px = data.data;
    const bnd = state.boundary;
    for (let p = 0, k = 0; p < N; p++, k += 4) {
      const a = px[k + 3] / 255;
      const lum = 0.299 * px[k] + 0.587 * px[k + 1] + 0.114 * px[k + 2];
      const dark = Math.min(255, Math.max(0, ((255 - lum) * a * 255) / 210));
      bnd[p] = dark > 110 ? 1 : 0;
      px[k] = INK[0]; px[k + 1] = INK[1]; px[k + 2] = INK[2];
      px[k + 3] = dark;
    }
    lctx.putImageData(data, 0, 0);

    // Livello dei colori: bianco o lavoro salvato.
    cctx.globalCompositeOperation = 'source-over';
    cctx.fillStyle = '#fff';
    cctx.fillRect(0, 0, SIZE, SIZE);
    const saved = storageGet(keyOf(t, i));
    if (saved) {
      try {
        const s = await loadImage(saved);
        if (token !== state.loadToken) return;
        cctx.drawImage(s, 0, 0, SIZE, SIZE);
      } catch (e) { /* salvataggio illeggibile: si parte da bianco */ }
    }
    loading.classList.add('done');
  }

  // ------------------------------------------------------------ secchiello
  function toCanvas(ev) {
    const r = board.getBoundingClientRect();
    return {
      x: Math.floor(((ev.clientX - r.left) / r.width) * SIZE),
      y: Math.floor(((ev.clientY - r.top) / r.height) * SIZE),
    };
  }

  // Se il bimbo tocca proprio la linea, cerca la zona libera piu' vicina.
  function nearestOpen(x, y) {
    const b = state.boundary;
    if (x >= 0 && y >= 0 && x < SIZE && y < SIZE && !b[y * SIZE + x]) return { x, y };
    for (let r = 1; r <= 14; r++) {
      for (let dy = -r; dy <= r; dy++) {
        for (let dx = -r; dx <= r; dx++) {
          if (Math.abs(dx) !== r && Math.abs(dy) !== r) continue;
          const nx = x + dx;
          const ny = y + dy;
          if (nx < 0 || ny < 0 || nx >= SIZE || ny >= SIZE) continue;
          if (!b[ny * SIZE + nx]) return { x: nx, y: ny };
        }
      }
    }
    return null;
  }

  function floodRegion(sx, sy) {
    const b = state.boundary;
    const mask = new Uint8Array(N);
    let minX = sx, maxX = sx, minY = sy, maxY = sy;
    const stack = [sx, sy];
    while (stack.length) {
      const y = stack.pop();
      let x = stack.pop();
      const row = y * SIZE;
      if (mask[row + x] || b[row + x]) continue;
      while (x > 0 && !b[row + x - 1] && !mask[row + x - 1]) x--;
      let up = false, down = false;
      if (x < minX) minX = x;
      if (y < minY) minY = y;
      if (y > maxY) maxY = y;
      for (; x < SIZE && !b[row + x] && !mask[row + x]; x++) {
        mask[row + x] = 1;
        if (y > 0) {
          const o = !b[row - SIZE + x] && !mask[row - SIZE + x];
          if (o && !up) { stack.push(x, y - 1); up = true; } else if (!o) up = false;
        }
        if (y < SIZE - 1) {
          const o = !b[row + SIZE + x] && !mask[row + SIZE + x];
          if (o && !down) { stack.push(x, y + 1); down = true; } else if (!o) down = false;
        }
      }
      if (x - 1 > maxX) maxX = x - 1;
    }
    // Allarga di 2px sotto le linee per evitare aloni bianchi sui bordi.
    for (let pass = 2; pass <= 3; pass++) {
      const x0 = Math.max(0, minX - 1), x1 = Math.min(SIZE - 1, maxX + 1);
      const y0 = Math.max(0, minY - 1), y1 = Math.min(SIZE - 1, maxY + 1);
      for (let y = y0; y <= y1; y++) {
        for (let x = x0; x <= x1; x++) {
          const p = y * SIZE + x;
          if (mask[p] || !b[p]) continue;
          if ((x > 0 && mask[p - 1] && mask[p - 1] < pass) ||
              (x < SIZE - 1 && mask[p + 1] && mask[p + 1] < pass) ||
              (y > 0 && mask[p - SIZE] && mask[p - SIZE] < pass) ||
              (y < SIZE - 1 && mask[p + SIZE] && mask[p + SIZE] < pass)) {
            mask[p] = pass;
          }
        }
      }
      minX = x0; maxX = x1; minY = y0; maxY = y1;
    }
    return { mask, minX, maxX, minY, maxY };
  }

  function hexToRgb(h) {
    const n = parseInt(h.slice(1), 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }

  function hslToRgb(h, s, l) {
    const k = (n) => (n + h / 30) % 12;
    const a = s * Math.min(l, 1 - l);
    const fn = (n) => l - a * Math.max(-1, Math.min(k(n) - 3, Math.min(9 - k(n), 1)));
    return [Math.round(fn(0) * 255), Math.round(fn(8) * 255), Math.round(fn(4) * 255)];
  }

  function fillAt(x, y) {
    finishAnim();
    const start = nearestOpen(x, y);
    if (!start) return;

    const { mask, minX, maxX, minY, maxY } = floodRegion(start.x, start.y);
    const w = maxX - minX + 1;
    const h = maxY - minY + 1;

    // Se la zona e' gia' di quel colore non serve fare nulla.
    const rainbow = state.color === 'rainbow';
    const rgb = rainbow ? null : hexToRgb(state.color);
    const before = cctx.getImageData(minX, minY, w, h);
    if (!rainbow) {
      const k = ((start.y - minY) * w + (start.x - minX)) * 4;
      const bp = before.data;
      if (bp[k] === rgb[0] && bp[k + 1] === rgb[1] && bp[k + 2] === rgb[2]) {
        sfx.tap();
        return;
      }
    }

    state.undo.push({ x: minX, y: minY, data: before });
    if (state.undo.length > MAX_UNDO) state.undo.shift();

    const out = new ImageData(w, h);
    const o = out.data;
    for (let yy = 0; yy < h; yy++) {
      const row = (yy + minY) * SIZE + minX;
      for (let xx = 0; xx < w; xx++) {
        if (!mask[row + xx]) continue;
        const k = (yy * w + xx) * 4;
        let c = rgb;
        if (rainbow) c = hslToRgb(((xx / w) * 0.55 + (yy / h) * 0.45) * 320, 0.9, 0.62);
        o[k] = c[0]; o[k + 1] = c[1]; o[k + 2] = c[2]; o[k + 3] = 255;
      }
    }
    const tmp = document.createElement('canvas');
    tmp.width = w;
    tmp.height = h;
    tmp.getContext('2d').putImageData(out, 0, 0);

    // Animazione: il colore si spande dal punto toccato.
    const maxR = Math.max(
      Math.hypot(start.x - minX, start.y - minY), Math.hypot(start.x - maxX, start.y - minY),
      Math.hypot(start.x - minX, start.y - maxY), Math.hypot(start.x - maxX, start.y - maxY)) + 4;
    const dur = Math.min(520, 180 + maxR * 0.9);
    const t0 = performance.now();
    const anim = { done: false };
    const commit = () => {
      if (anim.done) return;
      anim.done = true;
      cctx.drawImage(tmp, minX, minY);
      state.anim = null;
      scheduleSave();
    };
    anim.finish = commit;
    state.anim = anim;
    const step = (now) => {
      if (anim.done) return;
      const p = Math.min(1, (now - t0) / dur);
      if (p >= 1) { commit(); return; }
      const e = 1 - Math.pow(1 - p, 3);
      cctx.save();
      cctx.beginPath();
      cctx.arc(start.x, start.y, Math.max(1, e * maxR), 0, Math.PI * 2);
      cctx.clip();
      cctx.drawImage(tmp, minX, minY);
      cctx.restore();
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
    sfx.fill();
  }

  function finishAnim() {
    if (state.anim) state.anim.finish();
  }

  // ------------------------------------------------------------ salvataggio automatico
  let saveTimer = 0;
  function scheduleSave() {
    clearTimeout(saveTimer);
    const t = state.theme, i = state.drawing;
    saveTimer = setTimeout(() => saveProgress(t, i), 400);
  }

  function composite(size) {
    const c = document.createElement('canvas');
    c.width = size;
    c.height = size;
    const x = c.getContext('2d');
    x.fillStyle = '#fff';
    x.fillRect(0, 0, size, size);
    x.drawImage(colorCanvas, 0, 0, size, size);
    x.drawImage(lineCanvas, 0, 0, size, size);
    return c;
  }

  function isBlank() {
    const d = cctx.getImageData(0, 0, SIZE, SIZE).data;
    for (let k = 0; k < d.length; k += 16) {
      if (d[k] !== 255 || d[k + 1] !== 255 || d[k + 2] !== 255) return false;
    }
    return true;
  }

  function saveProgress(t, i) {
    if (t !== state.theme || i !== state.drawing) return;
    const key = keyOf(t, i);
    if (isBlank()) {
      storageDel(key);
      storageDel(key + ':thumb');
      return;
    }
    storageSet(key + ':thumb', composite(240).toDataURL('image/jpeg', 0.85));
    if (!storageSet(key, colorCanvas.toDataURL('image/png'))) {
      // Memoria piena: teniamo almeno la miniatura.
      storageDel(key);
    }
  }

  // ------------------------------------------------------------ azioni
  function undo() {
    finishAnim();
    const u = state.undo.pop();
    if (!u) { sfx.tap(); return; }
    cctx.putImageData(u.data, u.x, u.y);
    sfx.undo();
    scheduleSave();
  }

  function clearDrawing() {
    finishAnim();
    state.undo.push({ x: 0, y: 0, data: cctx.getImageData(0, 0, SIZE, SIZE) });
    if (state.undo.length > MAX_UNDO) state.undo.shift();
    cctx.fillStyle = '#fff';
    cctx.fillRect(0, 0, SIZE, SIZE);
    sfx.undo();
    scheduleSave();
  }

  function saveImage() {
    finishAnim();
    const c = composite(SIZE);
    const name = THEMES[state.theme].drawings[state.drawing].name.toLowerCase().replace(/\s+/g, '-');
    const fileName = `secchiello-magico-${name}.png`;
    const flash = document.createElement('div');
    flash.className = 'flash';
    fx.appendChild(flash);
    setTimeout(() => flash.remove(), 450);
    confetti();
    sfx.tada();
    saveProgress(state.theme, state.drawing);
    c.toBlob(async (blob) => {
      if (!blob) return;
      const file = new File([blob], fileName, { type: 'image/png' });
      try {
        if (navigator.canShare && navigator.canShare({ files: [file] }) && /Mobi|iPad|Android/i.test(navigator.userAgent)) {
          await navigator.share({ files: [file], title: 'Il Secchiello Magico' });
          return;
        }
      } catch (e) {
        if (e && e.name === 'AbortError') return;
      }
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = fileName;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 2000);
    }, 'image/png');
  }

  function nextDrawing() {
    const n = THEMES[state.theme].drawings.length;
    sfx.tap();
    go(`#/${state.theme}/${(state.drawing + 1) % n}`);
  }

  // ------------------------------------------------------------ effetti
  function sparkle(clientX, clientY, color) {
    const s = document.createElement('div');
    s.className = 'sparkle';
    s.style.left = clientX + 'px';
    s.style.top = clientY + 'px';
    const cols = color === 'rainbow' ? ['#FF4D4D', '#FFC83D', '#3DBE6B', '#2F8CFF', '#7C5CFF'] : [color === '#FFFFFF' ? '#E9E1D6' : color];
    let html = `<b style="--c:${cols[0]}"></b>`;
    for (let k = 0; k < 8; k++) {
      const a = (k / 8) * Math.PI * 2;
      html += `<i style="--c:${cols[k % cols.length]};--dx:${Math.cos(a) * 46}px;--dy:${Math.sin(a) * 46}px"></i>`;
    }
    s.innerHTML = html;
    fx.appendChild(s);
    setTimeout(() => s.remove(), 700);
  }

  function confetti() {
    const cols = PALETTE.filter((c) => c !== 'rainbow' && c !== '#2E2A3B' && c !== '#FFFFFF');
    for (let k = 0; k < 60; k++) {
      const c = document.createElement('div');
      c.className = 'confetti' + (k % 3 === 0 ? ' round' : '');
      c.style.left = Math.random() * 100 + 'vw';
      c.style.background = cols[k % cols.length];
      c.style.setProperty('--t', 1.6 + Math.random() * 1.6 + 's');
      c.style.setProperty('--dx', (Math.random() - 0.5) * 200 + 'px');
      c.style.setProperty('--r', (Math.random() - 0.5) * 1080 + 'deg');
      c.style.animationDelay = Math.random() * 0.4 + 's';
      fx.appendChild(c);
      setTimeout(() => c.remove(), 3800);
    }
  }

  // ------------------------------------------------------------ eventi
  board.addEventListener('pointerdown', (ev) => {
    if (!loading.classList.contains('done')) return;
    if (ev.pointerType === 'mouse' && ev.button !== 0) return;
    ev.preventDefault();
    const p = toCanvas(ev);
    sparkle(ev.clientX, ev.clientY, state.color);
    fillAt(p.x, p.y);
  });
  board.addEventListener('contextmenu', (e) => e.preventDefault());

  const confirmBox = $('#confirm');
  document.addEventListener('click', (ev) => {
    const btn = ev.target.closest('[data-action]');
    if (!btn) return;
    switch (btn.dataset.action) {
      case 'home': sfx.tap(); go('#/'); break;
      case 'gallery': sfx.tap(); go(`#/${state.theme}`); break;
      case 'undo': undo(); break;
      case 'clear': sfx.tap(); confirmBox.hidden = false; break;
      case 'confirm-no': sfx.tap(); confirmBox.hidden = true; break;
      case 'confirm-yes': confirmBox.hidden = true; clearDrawing(); break;
      case 'save': saveImage(); break;
      case 'next': nextDrawing(); break;
      case 'sound':
        state.muted = !state.muted;
        storageSet('muted', state.muted ? '1' : '0');
        updateSoundBtn();
        sfx.tap();
        break;
      default: break;
    }
  });

  // Ctrl/Cmd+Z per gli adulti al computer
  document.addEventListener('keydown', (ev) => {
    if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === 'z' && !screens.paint.hidden) {
      ev.preventDefault();
      undo();
    }
  });

  // Evita il gesto "pinch" su Safari iOS
  document.addEventListener('gesturestart', (e) => e.preventDefault());

  window.addEventListener('pagehide', () => {
    if (!screens.paint.hidden) { finishAnim(); saveProgress(state.theme, state.drawing); }
  });
  window.addEventListener('hashchange', route);

  if ('serviceWorker' in navigator && location.protocol.startsWith('http')) {
    window.addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
  }

  renderPalette();
  route();
})();
