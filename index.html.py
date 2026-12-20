<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Belinay — Senin İçin</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap" rel="stylesheet" />
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body {
      width: 100%;
      height: 100%;
      background: #0a0408;
      overflow: hidden;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .stage {
      position: relative;
      height: 100vh;
      aspect-ratio: 9 / 16;
      max-width: 100vw;
      background: radial-gradient(circle at 60% 45%, #2d1222 0%, #14070f 48%, #090307 100%);
      box-shadow: 0 0 80px rgba(242, 98, 162, 0.2);
      overflow: hidden;
    }
    canvas {
      display: block;
      width: 100%;
      height: 100%;
    }
    .title-group {
      position: absolute;
      top: 16%;
      left: 50%;
      transform: translateX(-50%);
      display: flex;
      flex-direction: column;
      align-items: center;
      pointer-events: none;
      user-select: none;
      white-space: nowrap;
      animation: glowPulse 5.5s ease-in-out infinite;
    }
    .title-name {
      font-family: "Great Vibes", Georgia, cursive;
      font-size: clamp(68px, 14vw, 128px);
      line-height: 0.92;
      color: #fff5f9;
      text-shadow:
        0 0 18px rgba(255, 160, 200, 0.85),
        0 0 42px rgba(240, 88, 154, 0.65),
        0 4px 18px rgba(10, 2, 8, 0.9);
    }
    .title-sub {
      margin-top: -4px;
      margin-left: 16px;
      font-family: Georgia, "Times New Roman", serif;
      font-style: italic;
      font-size: clamp(16px, 3vw, 24px);
      letter-spacing: 0.08em;
      color: #ffe6f0;
      text-shadow:
        0 0 12px rgba(255, 130, 185, 0.75),
        0 2px 10px #0a0408;
    }
    @keyframes glowPulse {
      0%, 100% { filter: brightness(0.95); }
      50% { filter: brightness(1.12); }
    }
    .hint {
      position: absolute;
      right: 14px;
      bottom: 14px;
      font-family: system-ui, sans-serif;
      font-size: 11px;
      color: rgba(255, 224, 238, 0.45);
      pointer-events: none;
    }
  </style>
</head>
<body>
  <div class="stage">
    <canvas id="scene"></canvas>
    <div class="title-group">
      <div class="title-name">Belinay</div>
      <div class="title-sub">♡ senin için</div>
    </div>
    <div class="hint">Space: Duraklat</div>
  </div>

  <script>
    (() => {
      const canvas = document.getElementById("scene");
      const ctx = canvas.getContext("2d");
      const W = 540, H = 960;
      canvas.width = W;
      canvas.height = H;

      const TAU = Math.PI * 2;
      let t = 0, paused = false, last = performance.now();

      const rand = (s) => {
        const x = Math.sin(s * 127.1 + 311.7) * 43758.5453;
        return x - Math.floor(x);
      };

      const sparks = Array.from({ length: 75 }, (_, i) => ({
        x: rand(i * 3 + 1) * W,
        y: rand(i * 3 + 2) * H * 0.9,
        r: 0.9 + rand(i * 3 + 3) * 2.1,
        speed: 0.7 + rand(i * 5 + 4) * 1.4,
        phase: rand(i * 7 + 5) * TAU,
        gold: i % 3 === 0
      }));

      const drawSmoke = (time) => {
        const bg = ctx.createRadialGradient(W * 0.58, H * 0.46, 30, W * 0.5, H * 0.5, H * 0.65);
        bg.addColorStop(0, "#311425");
        bg.addColorStop(0.55, "#170912");
        bg.addColorStop(1, "#090307");
        ctx.fillStyle = bg;
        ctx.fillRect(0, 0, W, H);

        ctx.save();
        ctx.globalCompositeOperation = "screen";
        for (let i = 0; i < 6; i++) {
          const sx = W * (0.18 + 0.14 * i) + Math.sin(time * 0.25 + i * 1.4) * 32;
          const sy = H * (0.28 + (i % 3) * 0.22) + Math.cos(time * 0.2 + i) * 24;
          const r = 135 + (i % 2) * 55;
          const g = ctx.createRadialGradient(sx, sy, 10, sx, sy, r);
          g.addColorStop(0, i % 2 ? "rgba(210, 120, 155, 0.14)" : "rgba(180, 95, 130, 0.11)");
          g.addColorStop(1, "rgba(0, 0, 0, 0)");
          ctx.fillStyle = g;
          ctx.beginPath();
          ctx.arc(sx, sy, r, 0, TAU);
          ctx.fill();
        }
        ctx.restore();
      };

      const drawLeaf = (x, y, len, wid, angle) => {
        ctx.save();
        ctx.translate(x, y);
        ctx.rotate(angle);
        const g = ctx.createLinearGradient(0, 0, 0, -len);
        g.addColorStop(0, "#24311f");
        g.addColorStop(0.5, "#425937");
        g.addColorStop(1, "#2a3b23");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.bezierCurveTo(-wid, -len * 0.35, -wid * 0.75, -len * 0.8, 0, -len);
        ctx.bezierCurveTo(wid * 0.75, -len * 0.8, wid, -len * 0.35, 0, 0);
        ctx.fill();
        ctx.strokeStyle = "rgba(165, 200, 140, 0.32)";
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.lineTo(0, -len * 0.92);
        ctx.stroke();
        ctx.restore();
      };

      const drawBud = (x, y, len, wid, angle) => {
        ctx.save();
        ctx.translate(x, y);
        ctx.rotate(angle);
        const g = ctx.createLinearGradient(0, 0, 0, -len);
        g.addColorStop(0, "#6d8858");
        g.addColorStop(0.28, "#d59cb0");
        g.addColorStop(0.75, "#f3c7d8");
        g.addColorStop(1, "#d8a0b2");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.bezierCurveTo(-wid, -len * 0.32, -wid * 0.85, -len * 0.78, 0, -len);
        ctx.bezierCurveTo(wid * 0.85, -len * 0.78, wid, -len * 0.32, 0, 0);
        ctx.fill();
        ctx.strokeStyle = "rgba(120, 65, 85, 0.35)";
        ctx.lineWidth = 1.1;
        ctx.beginPath();
        ctx.moveTo(0, -6);
        ctx.quadraticCurveTo(-wid * 0.25, -len * 0.5, 0, -len);
        ctx.moveTo(0, -6);
        ctx.quadraticCurveTo(wid * 0.25, -len * 0.5, 0, -len);
        ctx.stroke();
        ctx.restore();
      };

      const drawLily = (cx, cy, radius, rot, sway, seed) => {
        ctx.save();
        ctx.translate(cx + sway, cy);
        ctx.rotate(rot);

        for (let k = 0; k < 6; k++) {
          const ang = (TAU * k) / 6 + (k % 2 ? 0.08 : -0.06);
          const len = radius * (k % 2 ? 0.94 : 1.04);
          const wid = len * 0.34;
          ctx.save();
          ctx.rotate(ang);

          const pg = ctx.createRadialGradient(0, -len * 0.16, 2, 0, -len * 0.55, len * 0.95);
          pg.addColorStop(0, "#ffe4ec");
          pg.addColorStop(0.22, "#e04f88");
          pg.addColorStop(0.62, "#f099bc");
          pg.addColorStop(0.92, "#fbe0ea");
          pg.addColorStop(1, "#ffffff");

          ctx.fillStyle = pg;
          ctx.shadowColor = "rgba(255, 110, 175, 0.35)";
          ctx.shadowBlur = 16;
          ctx.beginPath();
          ctx.moveTo(0, 0);
          ctx.bezierCurveTo(-wid, -len * 0.36, -wid * 1.12, -len * 0.82, 0, -len);
          ctx.bezierCurveTo(wid * 1.12, -len * 0.82, wid, -len * 0.36, 0, 0);
          ctx.fill();

          ctx.shadowBlur = 0;
          ctx.strokeStyle = "rgba(180, 35, 92, 0.28)";
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.moveTo(0, -8);
          ctx.lineTo(0, -len * 0.88);
          ctx.stroke();

          ctx.fillStyle = "rgba(145, 22, 68, 0.72)";
          for (let d = 0; d < 18; d++) {
            const dy = -len * (0.18 + rand(seed + k * 23 + d) * 0.48);
            const dx = (rand(seed + k * 31 + d * 2) - 0.5) * wid * 0.65;
            ctx.beginPath();
            ctx.arc(dx, dy, 1.0 + rand(seed + d) * 1.3, 0, TAU);
            ctx.fill();
          }
          ctx.restore();
        }

        for (let k = 0; k < 6; k++) {
          const ang = (TAU * (k + 0.5)) / 6 + 0.15;
          const r = radius * 0.42;
          const tx = Math.cos(ang) * r;
          const ty = Math.sin(ang) * r;
          ctx.strokeStyle = "#d9c29e";
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.moveTo(0, 0);
          ctx.quadraticCurveTo(tx * 0.45, ty * 0.45 - 10, tx, ty);
          ctx.stroke();

          ctx.fillStyle = "#7a2b1c";
          ctx.beginPath();
          ctx.ellipse(tx, ty, 6.2, 2.8, ang + 1.3, 0, TAU);
          ctx.fill();
        }
        ctx.fillStyle = "#a8c67e";
        ctx.beginPath();
        ctx.arc(0, 0, 5.2, 0, TAU);
        ctx.fill();

        ctx.restore();
      };

      const drawBouquet = (time) => {
        const sway = Math.sin(time * 0.65) * 4;

        ctx.strokeStyle = "#4d6140";
        ctx.lineWidth = 6;
        ctx.lineCap = "round";
        const stems = [
          [285, 960, 275, 760, 250, 620, 195 + sway * 0.4, 515],
          [285, 960, 290, 740, 315, 610, 340 + sway * 0.5, 495],
          [285, 960, 255, 780, 210, 680, 165 + sway * 0.4, 615],
          [285, 960, 310, 810, 355, 750, 395 + sway * 0.4, 710]
        ];
        for (const s of stems) {
          ctx.beginPath();
          ctx.moveTo(s[0], s[1]);
          ctx.bezierCurveTo(s[2], s[3], s[4], s[5], s[6], s[7]);
          ctx.stroke();
        }

        drawLeaf(270, 855, 118, 28, -0.75 + sway * 0.005);
        drawLeaf(296, 875, 112, 26, 0.92 + sway * 0.005);
        drawLeaf(252, 795, 128, 26, -1.05 + sway * 0.004);
        drawLeaf(308, 825, 108, 24, 1.18 + sway * 0.004);

        drawBud(162 + sway * 0.7, 488, 122, 26, -0.35);
        drawBud(335 + sway * 0.4, 622, 88, 20, 0.35);
        drawBud(190 + sway * 0.4, 805, 78, 19, -0.3);

        drawLily(208, 520, 86, -0.25, sway * 0.5, 11);
        drawLily(345, 502, 102, 0.35, sway * 0.6, 29);
        drawLily(168, 625, 118, -0.18, sway * 0.7, 47);
        drawLily(385, 725, 116, 0.42, sway * 0.8, 71);
      };

      const drawSparks = (time) => {
        ctx.save();
        for (const s of sparks) {
          const a = 0.25 + 0.75 * Math.pow(0.5 + 0.5 * Math.sin(time * s.speed + s.phase), 3);
          ctx.fillStyle = s.gold ? `rgba(255, 224, 155, ${a})` : `rgba(255, 232, 246, ${a})`;
          ctx.beginPath();
          ctx.arc(s.x, s.y + Math.sin(time * 0.4 + s.phase) * 6, s.r, 0, TAU);
          ctx.fill();
          if (a > 0.75 && s.r > 2.0) {
            ctx.fillRect(s.x - s.r * 3, s.y - 0.5, s.r * 6, 1);
            ctx.fillRect(s.x - 0.5, s.y - s.r * 3, 1, s.r * 6);
          }
        }
        ctx.restore();
      };

      const loop = (now) => {
        const dt = Math.min((now - last) / 1000, 0.05);
        last = now;
        if (!paused) t += dt;

        drawSmoke(t);
        drawBouquet(t);
        drawSparks(t);
        requestAnimationFrame(loop);
      };

      window.addEventListener("keydown", (e) => {
        if (e.code === "Space") {
          e.preventDefault();
          paused = !paused;
        }
      });

      requestAnimationFrame(loop);
    })();
  </script>
</body>
</html>