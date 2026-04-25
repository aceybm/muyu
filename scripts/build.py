#!/usr/bin/env python3
"""Build index.html by inlining audio-data.js into a Minecraft-themed template."""

from pathlib import Path

ROOT = Path(__file__).parent.parent
AUDIO_JS = (ROOT / "src" / "audio-data.js").read_text()
OUT = ROOT / "index.html"

HEAD = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<title>OH Bay · 跟我读</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" rel="stylesheet">
<style>
  :root {
    --grass:#5DBB52; --grass-dark:#3D8A35; --dirt:#8B5A2B; --dirt-dark:#5D3A1A;
    --stone:#7F7F7F; --stone-dark:#4F4F4F; --diamond:#4FE3D2; --diamond-dark:#2BA89A;
    --redstone:#C92D2D; --gold:#F9C846; --gold-dark:#B58A2A;
    --lapis:#2C5BA0; --tnt:#D63A1F; --sky:#87CEEB; --night:#0B1A3A;
    --ink:#FFFFFF; --shadow:#1F1F1F;
  }
  *,*::before,*::after { box-sizing: border-box; margin:0; padding:0; }
  html { -webkit-text-size-adjust:100%; }
  body {
    background: var(--sky);
    background-image:
      linear-gradient(180deg, var(--sky) 0%, var(--sky) 60%, #B8E5F2 60%, #B8E5F2 100%);
    font-family: 'Press Start 2P', system-ui, monospace;
    color: var(--ink);
    image-rendering: pixelated;
    -webkit-font-smoothing: none;
    -moz-osx-font-smoothing: grayscale;
    -webkit-tap-highlight-color: transparent;
    user-select: none;
    -webkit-user-select: none;
    overscroll-behavior-y: contain;
    min-height: 100vh;
    padding: 12px 12px 100px;
    padding-top: max(12px, env(safe-area-inset-top));
    padding-bottom: calc(96px + env(safe-area-inset-bottom));
  }
  /* === Pixel-block helper: 3D border via box-shadow insets === */
  .block {
    border: 0;
    box-shadow:
      inset 4px 4px 0 0 rgba(255,255,255,0.35),
      inset -4px -4px 0 0 rgba(0,0,0,0.35),
      0 4px 0 0 var(--shadow);
  }
  /* === Header (Minecraft hotbar style) === */
  header {
    position: sticky;
    top: env(safe-area-inset-top, 0);
    z-index: 50;
    background: var(--stone-dark);
    box-shadow:
      inset 3px 3px 0 0 #9A9A9A,
      inset -3px -3px 0 0 #2A2A2A,
      0 4px 0 0 var(--shadow);
    padding: 10px 14px;
    margin: -12px -12px 16px;
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
  }
  .title {
    font-size: 14px;
    letter-spacing: 1px;
    text-shadow: 2px 2px 0 var(--shadow);
  }
  .title .o { color: var(--gold); }
  .title .h { color: var(--diamond); }
  .title .b { color: var(--grass); }
  .title .a { color: var(--gold); }
  .title .y { color: var(--diamond); }
  .all-btn {
    font-family: inherit;
    font-size: 9px;
    padding: 8px 10px;
    background: var(--grass);
    color: var(--ink);
    text-shadow: 1px 1px 0 var(--shadow);
    border: 0;
    cursor: pointer;
    box-shadow:
      inset 3px 3px 0 0 rgba(255,255,255,0.4),
      inset -3px -3px 0 0 rgba(0,0,0,0.4);
  }
  .all-btn:active { transform: translate(1px,1px); }
  .all-btn[disabled] { background: var(--stone); cursor: default; }
  /* === Cards === */
  main { display: flex; flex-direction: column; gap: 16px; max-width: 480px; margin: 0 auto; }
  .card {
    position: relative;
    padding: 18px 16px 16px;
    background: #FFFFFF;
    color: #2B2118;
    transition: transform 0.2s, opacity 0.2s, filter 0.2s;
  }
  .card.dim { opacity: 0.4; filter: grayscale(0.6); }
  .card.active { transform: scale(1.02); }
  .card .num {
    position: absolute; top: -10px; left: 12px;
    width: 28px; height: 28px;
    background: var(--gold);
    color: var(--shadow);
    font-size: 12px;
    display: flex; align-items: center; justify-content: center;
    box-shadow:
      inset 3px 3px 0 0 rgba(255,255,255,0.5),
      inset -3px -3px 0 0 rgba(0,0,0,0.3);
  }
  .card:nth-child(even) .num { background: var(--diamond); color: var(--shadow); }
  .card .deco {
    position: absolute; top: -12px; right: 12px;
    font-size: 28px;
    transform: scale(1) translateZ(0);
    image-rendering: pixelated;
    filter: contrast(1.1);
  }
  .card .text {
    font-family: 'VT323', monospace;
    font-size: 26px;
    line-height: 1.35;
    margin: 8px 0 14px;
    word-break: keep-all;
    cursor: pointer;
    padding: 6px 4px;
    border-radius: 0;
    transition: background 0.15s;
    position: relative;
  }
  .card .text::after {
    content: '👆 点读';
    position: absolute;
    bottom: -4px; right: 4px;
    font-family: 'Press Start 2P', monospace;
    font-size: 7px;
    color: var(--stone);
    background: rgba(255,255,255,0.8);
    padding: 2px 4px;
    pointer-events: none;
  }
  .card.night .text::after { background: rgba(11,26,58,0.8); color: var(--diamond); }
  .card .text:active { background: rgba(249,200,70,0.25); }
  .card .text.tap-read { background: rgba(249,200,70,0.4); }
  .card .row { display: flex; align-items: center; gap: 12px; }
  .play-btn {
    flex: 0 0 auto;
    width: 56px; height: 56px;
    background: var(--grass);
    color: var(--ink);
    font-size: 20px;
    border: 0;
    cursor: pointer;
    display: flex; align-items: center; justify-content: center;
    box-shadow:
      inset 4px 4px 0 0 rgba(255,255,255,0.45),
      inset -4px -4px 0 0 rgba(0,0,0,0.45);
    text-shadow: 1px 1px 0 var(--shadow);
  }
  .play-btn:active { transform: translate(1px,1px); }
  .play-btn.playing { background: var(--redstone); }
  .progress {
    flex: 1; height: 8px;
    background: var(--stone-dark);
    box-shadow: inset 2px 2px 0 0 rgba(0,0,0,0.4);
    position: relative; overflow: hidden;
  }
  .progress .bar {
    position: absolute; left: 0; top: 0; bottom: 0;
    width: 0%;
    background: var(--gold);
    box-shadow: inset 2px 2px 0 0 rgba(255,255,255,0.4);
    transition: width 0.1s linear;
  }
  .repeat-pill {
    flex: 0 0 auto;
    font-size: 9px;
    padding: 6px 8px;
    background: var(--lapis);
    color: var(--ink);
    text-shadow: 1px 1px 0 var(--shadow);
    box-shadow:
      inset 2px 2px 0 0 rgba(255,255,255,0.3),
      inset -2px -2px 0 0 rgba(0,0,0,0.3);
  }
  /* === Word color rules === */
  .w-shout { color: var(--gold-dark); font-weight: bold; text-shadow: 1px 1px 0 var(--gold); }
  .w-act   { color: var(--grass-dark); font-weight: bold; }
  .w-red   { color: var(--redstone); font-weight: bold; }
  .w-yel   { background: var(--gold); color: var(--shadow); padding: 0 6px; box-shadow: inset 1px 1px 0 rgba(255,255,255,0.4), inset -1px -1px 0 rgba(0,0,0,0.3); }
  .w-blu   { color: var(--diamond-dark); font-weight: bold; }
  .w-up { display: inline-block; color: var(--diamond-dark); font-weight: bold; }
  .w-up.u2 { transform: translateY(-4px); }
  .w-up.u3 { transform: translateY(-9px); }
  .yum {
    font-family: 'VT323', monospace;
    font-size: 32px;
    color: var(--gold-dark);
    text-shadow: 2px 2px 0 var(--gold);
    display: inline-block;
    animation: yum 0.6s ease-in-out infinite;
  }
  @keyframes yum { 0%,100% { transform: translateY(0) rotate(-2deg); } 50% { transform: translateY(-3px) rotate(2deg); } }
  /* === Card 5 night === */
  .card.night { background: var(--night); color: var(--ink); }
  .card.night .text { color: var(--ink); }
  .card.night .moon { position: absolute; top: 8px; right: 50px; font-size: 18px; }
  /* === Footer hearts === */
  footer {
    position: fixed;
    left: 0; right: 0;
    bottom: 0;
    background: var(--dirt-dark);
    box-shadow:
      inset 3px 3px 0 0 #A87444,
      inset -3px -3px 0 0 #3A220F,
      0 -4px 0 0 var(--shadow);
    padding: 12px 16px calc(12px + env(safe-area-inset-bottom));
    display: flex; align-items: center; justify-content: center; gap: 10px;
    z-index: 40;
  }
  .heart {
    width: 24px; height: 24px;
    background: var(--stone);
    -webkit-mask: var(--heart-mask) center/contain no-repeat;
            mask: var(--heart-mask) center/contain no-repeat;
    transition: background 0.3s;
  }
  .heart.full { background: var(--redstone); }
  /* unicode heart fallback (mask not always reliable) */
  .heart-fallback { font-size: 22px; color: var(--stone); text-shadow: 1px 1px 0 var(--shadow); transition: color 0.3s; }
  .heart-fallback.full { color: var(--redstone); }
  /* === Achievement toast === */
  #toast {
    position: fixed; left: 50%; top: 30%;
    transform: translateX(-50%) scale(0);
    background: var(--shadow);
    color: var(--gold);
    padding: 16px 22px;
    text-align: center;
    box-shadow:
      inset 3px 3px 0 0 #6B6B6B,
      inset -3px -3px 0 0 #0A0A0A,
      0 6px 0 0 #000;
    z-index: 100;
    font-size: 11px;
    line-height: 1.6;
    transition: transform 0.4s cubic-bezier(0.5, 1.6, 0.5, 1);
    pointer-events: none;
  }
  #toast.show { transform: translateX(-50%) scale(1); }
  #toast .ach { color: var(--ink); font-size: 9px; margin-bottom: 8px; }
  /* === Hint banner === */
  .hint {
    text-align: center;
    font-size: 9px;
    color: var(--shadow);
    background: rgba(255,255,255,0.7);
    padding: 8px 12px;
    margin: 0 auto 12px;
    max-width: 480px;
    box-shadow:
      inset 2px 2px 0 0 rgba(255,255,255,0.7),
      inset -2px -2px 0 0 rgba(0,0,0,0.15);
    line-height: 1.6;
  }
</style>
</head>
<body>
  <header>
    <div class="title">
      <span class="o">O</span><span class="h">H</span>
      <span> </span>
      <span class="b">B</span><span class="a">a</span><span class="y">y</span>
    </div>
    <button class="all-btn" id="allBtn">▶ 全部朗读</button>
  </header>

  <div class="hint">点文字 = 听一遍 ｜ 点 ▶ = 练 3 遍</div>

  <main id="cards"></main>

  <footer id="hearts"></footer>

  <div id="toast" role="status" aria-live="polite">
    <div class="ach">★ Achievement Unlocked ★</div>
    <div>跟读完成！</div>
  </div>

<script>
"""

# AUDIO_JS contents go here as a script block (it defines `const AUDIO_DATA`)

TAIL = r"""
</script>
<script>
(() => {
  'use strict';
  const SENTENCES = [
    {
      id: 1, audio: AUDIO_DATA[0], deco: '👋',
      html: `<span class="w-shout">Hi!</span> I'm Mu Yushu. I'm in Class 4, Grade 1.`
    },
    {
      id: 2, audio: AUDIO_DATA[1], deco: '🧭',
      html: `Today, <span class="w-act">come</span> to OH Bay with me!`
    },
    {
      id: 3, audio: AUDIO_DATA[2], deco: '🎡',
      html: `OH Bay is in Shenzhen, by the sea. <span class="w-shout">Look!</span> A big Ferris wheel! It goes <span class="w-up u1">up</span>, <span class="w-up u2">up</span>, <span class="w-up u3">up</span> — so high!`
    },
    {
      id: 4, audio: AUDIO_DATA[3], deco: '🍎',
      html: `I <span class="w-act">come</span> here with Mom and Dad. We <span class="w-act">walk</span>. We <span class="w-act">play</span>. We <span class="w-act">eat</span> good food. <span class="yum">Yum, yum, yum!</span>`
    },
    {
      id: 5, audio: AUDIO_DATA[4], deco: '🌙', night: true,
      html: `At night, the lights go on. <span class="w-red">Red</span>, <span class="w-yel">yellow</span>, <span class="w-blu">blue</span> — so pretty!`
    },
    {
      id: 6, audio: AUDIO_DATA[5], deco: '❤️',
      html: `I <span class="w-act">love</span> OH Bay! <span class="w-act">Come</span> and <span class="w-act">see</span>. <span class="w-shout">Bye-bye!</span>`
    }
  ];

  const REPEATS = 3;
  const GAP_MS = 1000;
  const todayKey = 'oh-bay-mc-' + new Date().toISOString().slice(0,10);

  // === Build DOM ===
  const cardsEl = document.getElementById('cards');
  const heartsEl = document.getElementById('hearts');
  const allBtn = document.getElementById('allBtn');
  const toast = document.getElementById('toast');

  const cards = SENTENCES.map((s, i) => {
    const card = document.createElement('section');
    card.className = 'card block' + (s.night ? ' night' : '');
    card.dataset.idx = i;
    card.innerHTML = `
      <div class="num">${s.id}</div>
      <div class="deco">${s.deco}</div>
      ${s.night ? '<div class="moon">🌙</div>' : ''}
      <div class="text">${s.html}</div>
      <div class="row">
        <button class="play-btn" aria-label="play sentence ${s.id}">▶</button>
        <div class="progress"><div class="bar"></div></div>
        <span class="repeat-pill">×${REPEATS}</span>
      </div>
    `;
    cardsEl.appendChild(card);

    const audio = document.createElement('audio');
    audio.src = s.audio;
    audio.preload = 'metadata';
    audio.playsInline = true;
    audio.setAttribute('webkit-playsinline','');
    card.appendChild(audio);

    return {
      card,
      audio,
      btn: card.querySelector('.play-btn'),
      bar: card.querySelector('.bar'),
      pill: card.querySelector('.repeat-pill'),
      text: card.querySelector('.text'),
    };
  });

  const hearts = SENTENCES.map((_, i) => {
    const h = document.createElement('div');
    h.className = 'heart-fallback';
    h.textContent = '♥';
    heartsEl.appendChild(h);
    return h;
  });

  // === State ===
  let currentLoop = null; // { idx, count, timer, audio, mode }

  function loadProgress() {
    try {
      const raw = localStorage.getItem(todayKey);
      return raw ? JSON.parse(raw) : Array(6).fill(false);
    } catch { return Array(6).fill(false); }
  }
  function saveProgress(p) {
    try { localStorage.setItem(todayKey, JSON.stringify(p)); } catch {}
  }
  function renderProgress() {
    const p = loadProgress();
    p.forEach((done, i) => hearts[i].classList.toggle('full', !!done));
    if (p.every(Boolean)) showToast();
  }
  let toastShown = false;
  function showToast() {
    if (toastShown) return;
    toastShown = true;
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 3000);
  }
  function markDone(idx) {
    const p = loadProgress();
    if (!p[idx]) {
      p[idx] = true;
      saveProgress(p);
      renderProgress();
    }
  }

  function setActive(idx) {
    cards.forEach((c, i) => {
      c.card.classList.toggle('active', i === idx);
      c.card.classList.toggle('dim', idx !== null && i !== idx);
      if (i !== idx) {
        c.btn.classList.remove('playing');
        c.btn.textContent = '▶';
      }
    });
    if (idx === null) cards.forEach(c => c.card.classList.remove('dim'));
  }

  function stopAll() {
    if (currentLoop) {
      clearTimeout(currentLoop.timer);
      try { currentLoop.audio.pause(); currentLoop.audio.currentTime = 0; } catch {}
      currentLoop = null;
    }
    cards.forEach(c => {
      c.btn.classList.remove('playing');
      c.btn.textContent = '▶';
      c.bar.style.width = '0%';
      c.pill.textContent = '×' + REPEATS;
      c.text.classList.remove('tap-read');
    });
    setActive(null);
    allBtn.disabled = false;
    allBtn.textContent = '▶ 全部朗读';
  }

  // === Single-card loop ===
  function playCardLoop(idx) {
    const c = cards[idx];
    let count = 0;
    setActive(idx);
    c.btn.classList.add('playing');
    c.btn.textContent = '■';

    const onTime = () => {
      const d = c.audio.duration || 1;
      c.bar.style.width = Math.min(100, (c.audio.currentTime / d) * 100) + '%';
    };
    const cleanup = () => {
      c.audio.removeEventListener('timeupdate', onTime);
      c.audio.removeEventListener('ended', onEnd);
    };
    const onEnd = () => {
      count++;
      c.bar.style.width = '100%';
      if (count >= REPEATS) {
        cleanup();
        c.pill.textContent = '✓ done';
        markDone(idx);
        currentLoop = null;
        // Brief pause then reset UI so next click works fresh
        setTimeout(() => {
          if (!currentLoop) stopAll();
        }, 600);
        return;
      }
      c.pill.textContent = (count + 1) + '/' + REPEATS;
      currentLoop.timer = setTimeout(() => {
        if (!currentLoop) return;
        c.bar.style.width = '0%';
        c.audio.currentTime = 0;
        c.audio.play().catch(err => {
          console.warn('replay blocked', err);
          stopAll();
        });
      }, GAP_MS);
    };

    c.audio.addEventListener('timeupdate', onTime);
    c.audio.addEventListener('ended', onEnd);
    c.audio.currentTime = 0;
    c.pill.textContent = '1/' + REPEATS;

    const playPromise = c.audio.play();
    currentLoop = { idx, count, timer: null, audio: c.audio, cleanup };
    if (playPromise && playPromise.catch) {
      playPromise.catch(err => {
        console.error('initial play failed', err);
        stopAll();
        alert('播放失败，请确认设备未静音并重试');
      });
    }
  }

  // === Play-all sequence ===
  function playAll() {
    let i = 0;
    allBtn.disabled = true;
    allBtn.textContent = '■ 停止';
    allBtn.disabled = false;

    const playOne = () => {
      if (i >= cards.length) {
        stopAll();
        return;
      }
      const idx = i;
      const c = cards[idx];
      setActive(idx);
      c.btn.classList.add('playing');
      c.btn.textContent = '■';
      c.card.scrollIntoView({ behavior: 'smooth', block: 'center' });

      const onTime = () => {
        const d = c.audio.duration || 1;
        c.bar.style.width = Math.min(100, (c.audio.currentTime / d) * 100) + '%';
      };
      const onEnd = () => {
        c.audio.removeEventListener('timeupdate', onTime);
        c.audio.removeEventListener('ended', onEnd);
        c.bar.style.width = '100%';
        c.btn.classList.remove('playing');
        c.btn.textContent = '▶';
        markDone(idx);
        i++;
        currentLoop.timer = setTimeout(() => {
          if (currentLoop && currentLoop.mode === 'all') playOne();
        }, 600);
      };
      c.audio.addEventListener('timeupdate', onTime);
      c.audio.addEventListener('ended', onEnd);
      c.audio.currentTime = 0;
      const p = c.audio.play();
      currentLoop = { idx, count: 0, timer: null, audio: c.audio, mode: 'all' };
      if (p && p.catch) p.catch(err => { console.error(err); stopAll(); });
    };
    playOne();
  }

  // === Single tap-read (one play, no loop) ===
  function playOnce(idx) {
    const c = cards[idx];
    c.text.classList.add('tap-read');
    const onTime = () => {
      const d = c.audio.duration || 1;
      c.bar.style.width = Math.min(100, (c.audio.currentTime / d) * 100) + '%';
    };
    const onEnd = () => {
      c.audio.removeEventListener('timeupdate', onTime);
      c.audio.removeEventListener('ended', onEnd);
      c.text.classList.remove('tap-read');
      c.bar.style.width = '0%';
      currentLoop = null;
    };
    c.audio.addEventListener('timeupdate', onTime);
    c.audio.addEventListener('ended', onEnd);
    c.audio.currentTime = 0;
    const p = c.audio.play();
    currentLoop = { idx, count: 0, timer: null, audio: c.audio, mode: 'tap', cleanup: onEnd };
    if (p && p.catch) p.catch(err => { console.error(err); onEnd(); });
  }

  // === Wire up ===
  cards.forEach((c, idx) => {
    c.btn.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      if (currentLoop && currentLoop.idx === idx && currentLoop.mode !== 'all') {
        stopAll();
        return;
      }
      stopAll();
      playCardLoop(idx);
    });
    c.text.addEventListener('click', (e) => {
      e.preventDefault();
      // Tap anywhere in text: play this card's audio once
      if (currentLoop && currentLoop.idx === idx && currentLoop.mode === 'tap') {
        // Tap again to stop
        stopAll();
        c.text.classList.remove('tap-read');
        return;
      }
      stopAll();
      playOnce(idx);
    });
  });
  allBtn.addEventListener('click', () => {
    if (currentLoop && currentLoop.mode === 'all') {
      stopAll();
      return;
    }
    stopAll();
    playAll();
  });

  // Tap-anywhere unlock (helps Safari preload audio after first gesture)
  let unlocked = false;
  document.addEventListener('touchstart', () => {
    if (unlocked) return;
    unlocked = true;
    cards.forEach(c => {
      try {
        c.audio.muted = true;
        c.audio.play().then(() => {
          c.audio.pause();
          c.audio.currentTime = 0;
          c.audio.muted = false;
        }).catch(() => { c.audio.muted = false; });
      } catch {}
    });
  }, { once: true, passive: true });

  renderProgress();
})();
</script>
</body>
</html>
"""

OUT.write_text(HEAD + AUDIO_JS + TAIL)
print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
