/* The brain on the Omniscience page: thousands of small square cells, like the logo and the home page globe, folded
   into a brain and drawn with one WebGL2 shader (no library). What comes in on the left sends a pulse through the cells,
   and what it leads to lights up on the right. Without WebGL2 the picture in assets/img/web/brain.webp stays.
   Reduced motion and the pause button stop everything that moves by itself. */
(function () {
  const box = document.getElementById("brain");
  if (!box) return;
  const $$ = (s, el = box) => [...el.querySelectorAll(s)];
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const still = () => calm || document.body.classList.contains("still");

  /* ---- the shape ---- */
  // smooth noise in 3D: where it crosses zero, the surface folds in
  const P = new Uint8Array(512);
  { let s = 11; const r = () => (s = (s * 16807) % 2147483647) / 2147483647, a = [...Array(256).keys()];
    for (let i = 255; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    for (let i = 0; i < 512; i++) P[i] = a[i & 255]; }
  const fade = (t) => t * t * t * (t * (t * 6 - 15) + 10), mix = (a, b, t) => a + (b - a) * t;
  const grad = (h, x, y, z) => { h &= 15; const u = h < 8 ? x : y, v = h < 4 ? y : h === 12 || h === 14 ? x : z; return (h & 1 ? -u : u) + (h & 2 ? -v : v); };
  const noise = (x, y, z) => {
    const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z); x -= X; y -= Y; z -= Z;
    const u = fade(x), v = fade(y), w = fade(z), p = (i, j, k) => P[P[P[(X + i) & 255] + ((Y + j) & 255)] + ((Z + k) & 255)];
    const g = (i, j, k) => grad(p(i, j, k), x - i, y - j, z - k);
    return mix(mix(mix(g(0, 0, 0), g(1, 0, 0), u), mix(g(0, 1, 0), g(1, 1, 0), u), v), mix(mix(g(0, 0, 1), g(1, 0, 1), u), mix(g(0, 1, 1), g(1, 1, 1), u), v), w);
  };
  const step = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

  // each part is an ellipsoid: center, size, and how it is lit
  const PARTS = [
    { c: [0, .1, 0], r: [.66, .72, 1], n: 30000, kind: "top" },
    { c: [-.38, -.22, .14], r: [.29, .29, .66], n: 8000, kind: "side" },
    { c: [.38, -.22, .14], r: [.29, .29, .66], n: 8000, kind: "side" },
    { c: [0, -.4, -.62], r: [.5, .28, .33], n: 7000, kind: "low" },
    { c: [0, -.6, -.3], r: [.12, .36, .14], n: 1700, kind: "stem" },
  ];
  const at = (p, u) => {
    let [x, y, z] = u; const q = p.kind === "top";
    if (q) { // flat underneath, narrower at the front
      if (y < 0) y *= .62;
      x *= 1 - .2 * step(.1, 1, z); y *= 1 - .1 * step(.3, 1, z);
    }
    return [p.c[0] + x * p.r[0], p.c[1] + y * p.r[1], p.c[2] + z * p.r[2]];
  };
  const inside = (p, v, k) => { let y = (v[1] - p.c[1]) / p.r[1]; if (p.kind === "top" && y < 0) y /= .62; return ((v[0] - p.c[0]) / p.r[0]) ** 2 + y ** 2 + ((v[2] - p.c[2]) / p.r[2]) ** 2 < k; };
  const data = [];
  for (const p of PARTS) for (let i = 0; i < p.n; i++) {
    const y = 1 - (2 * (i + .5)) / p.n, m = Math.sqrt(1 - y * y), a = i * 2.399963;
    const u = [Math.cos(a) * m, y, Math.sin(a) * m], v = at(p, u);
    if (PARTS.some((o) => o !== p && inside(o, v, .97))) continue;
    let nx = u[0] / p.r[0], ny = u[1] / p.r[1], nz = u[2] / p.r[2]; const l = Math.hypot(nx, ny, nz); nx /= l; ny /= l; nz /= l;
    let fold, deep = 0;
    if (p.kind === "low") fold = Math.abs(Math.sin(v[1] * 52 + v[2] * 6 + noise(v[0] * 3, v[1] * 3, v[2] * 3) * 1.6)); // fine level lines
    else if (p.kind === "stem") fold = .75;
    else {
      const f = 4.6, w = .55, wx = noise(v[0] * 2.1 + 9, v[1] * 2.1, v[2] * 2.1) * w, wy = noise(v[0] * 2.1, v[1] * 2.1 + 5, v[2] * 2.1) * w;
      fold = step(0, .24, Math.abs(noise((v[0] + wx) * f + (v[0] > 0 ? 3 : 0), (v[1] + wy) * f, (v[2] + wx) * f + 2)));
      if (p.kind === "top") { const g = Math.exp(-((v[0] / .05) ** 2)) * step(-.1, .2, v[1]); fold *= 1 - g; deep = g * .1; } // between the halves
    }
    const s = 1 - (1 - Math.min(1, fold)) * .07 - deep;
    data.push(p.c[0] + (v[0] - p.c[0]) * s, p.c[1] + (v[1] - p.c[1]) * s, p.c[2] + (v[2] - p.c[2]) * s, nx, ny, nz, Math.min(1, fold), (P[i & 255] / 255 + i * .618) % 1);
  }
  const cells = new Float32Array(data), COUNT = cells.length / 8;

  /* ---- drawing ---- */
  const cv = document.createElement("canvas"), fx = document.createElement("canvas");
  const gl = cv.getContext("webgl2", { alpha: true, premultipliedAlpha: true, antialias: false });
  if (gl) box.classList.add("br-live");
  cv.className = "br-gl"; fx.className = "br-fx"; cv.setAttribute("aria-hidden", "true"); fx.setAttribute("aria-hidden", "true");
  const pad = box.querySelector(".br-c"), g = fx.getContext("2d"); box.prepend(fx); if (gl) pad.append(cv);
  const VS = `#version 300 es
  in vec3 p; in vec3 n; in vec2 f; uniform float yaw, pit, asp, px, t; uniform vec4 hit[4]; uniform float solid; out float v;
  vec3 turn(vec3 a){ float c=cos(yaw), s=sin(yaw); a=vec3(c*a.x+s*a.z,a.y,-s*a.x+c*a.z); c=cos(pit); s=sin(pit); return vec3(a.x,c*a.y-s*a.z,s*a.y+c*a.z); }
  void main(){
    vec3 a=turn(p), m=turn(n); float k=3.6/(3.6-a.z);
    float face=dot(m,normalize(vec3(0.,0.,3.6)-a));
    float light=max(dot(m,normalize(vec3(-.45,.75,.6))),0.);
    float fold=smoothstep(.25,.75,f.x);
    float w=0.; for(int i=0;i<4;i++){ if(hit[i].w<0.) continue; float d=distance(p,hit[i].xyz)-hit[i].w*1.5; w+=exp(-d*d*60.)*(1.-smoothstep(.7,1.7,hit[i].w))+exp(-pow(distance(p,hit[i].xyz)*3.4,2.))*exp(-hit[i].w*2.6)*1.3; }
    float idle=pow(max(0.,sin(t*.9+f.y*6.283)),24.)*.35;
    v=(fold*(.14+.82*light+.16*pow(1.-max(face,0.),3.))+.025)*smoothstep(-.02,.22,face);
    v=v+w*(.25+.75*fold)*step(0.,face)*.95+idle*fold*step(.1,face);
    gl_Position=vec4(a.x*k/asp*1.04,(a.y+.02)*k*1.04,-a.z*.4+solid*.02,1.);
    gl_PointSize=px*k*(.6+.4*fold)*(1.+min(w,1.)*.55);
    if(solid>0.){ v=1.; gl_PointSize=px*k*3.2; if(face<.05) gl_Position.z=2.; } // a hidden solid, so the far side stays hidden
  }`;
  const FS = `#version 300 es
  precision mediump float; in float v; out vec4 o; void main(){ if(v<.012) discard; float a=min(v,1.); o=vec4(vec3(.93,.95,1.)*a,a); }`;
  let U = {}, W = 1, H = 1, dpr = 1;
  if (gl) {
    const pr = gl.createProgram();
    for (const [k, s] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const h = gl.createShader(k); gl.shaderSource(h, s); gl.compileShader(h); gl.attachShader(pr, h); }
    ["p", "n", "f"].forEach((n, i) => gl.bindAttribLocation(pr, i, n));
    gl.linkProgram(pr); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, cells, gl.STATIC_DRAW);
    [[0, 3, 0], [1, 3, 12], [2, 2, 24]].forEach(([i, n, o]) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, gl.FLOAT, false, 32, o); });
    for (const n of ["yaw", "pit", "asp", "px", "t", "hit", "solid"]) U[n] = gl.getUniformLocation(pr, n);
    gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  }

  /* ---- what comes in and what it leads to ---- */
  const ins = $$(".br-in>*"), outs = $$(".br-out>*"), N = ins.length;
  const ENTER = [[-.1, .55, .72], [-.2, .1, .97], [-.4, -.3, .5], [-.1, .4, .85]], LEAVE = [[.1, .72, -.45], [.2, .3, -.85], [.25, -.4, -.8], [.1, .5, -.8]];
  let yaw = -1.12, drag = 0, pull = 0, pit = .1, now = -1, t0 = 0, story = 0, seen = false, wires = [], last = 0, clock = 0;
  const hits = [[0, 0, 0, -1], [0, 0, 0, -1], [0, 0, 0, -1], [0, 0, 0, -1]]; let next = 0;
  const hit = (p) => { hits[next] = [...p, 0]; next = (next + 1) % 4; };
  const spot = ([x, y, z]) => { // where a point of the brain is on the stage
    const Y = yaw + drag; let c = Math.cos(Y), s = Math.sin(Y), a = c * x + s * z, d = -s * x + c * z; c = Math.cos(pit); s = Math.sin(pit);
    const b = c * y - s * d; d = s * y + c * d; const k = 3.6 / (3.6 - d), r = pad.getBoundingClientRect(), o = box.getBoundingClientRect();
    return [r.left - o.left + r.width / 2 + (a * k * 1.04 * r.height) / 2, r.top - o.top + r.height / 2 - ((b + .02) * k * 1.04 * r.height) / 2];
  };
  const size = () => {
    dpr = Math.min(2, devicePixelRatio || 1); W = box.clientWidth; H = box.clientHeight; fx.width = W * dpr; fx.height = H * dpr;
    cv.width = pad.clientWidth * dpr; cv.height = pad.clientHeight * dpr; draw();
  };
  const edge = (el, side) => { const r = el.getBoundingClientRect(), o = box.getBoundingClientRect(), tall = innerWidth < 1000;
    return tall ? [r.left - o.left + r.width / 2, side < 0 ? r.bottom - o.top : r.top - o.top] : [side < 0 ? r.right - o.left : r.left - o.left, r.top - o.top + r.height / 2]; };
  const curve = (a, b) => { const tall = innerWidth < 1000, m = tall ? [a[0], (a[1] + b[1]) / 2] : [(a[0] + b[0]) / 2, a[1]], n = tall ? [b[0], (a[1] + b[1]) / 2] : [(a[0] + b[0]) / 2, b[1]];
    return (t) => { const q = 1 - t, f = (i) => q * q * q * a[i] + 3 * q * q * t * m[i] + 3 * q * t * t * n[i] + t * t * t * b[i]; return [f(0), f(1)]; }; };
  const line = (c, from, to, alpha, w) => { if (to <= from) return; g.beginPath(); for (let i = 0; i <= 40; i++) { const p = c(from + ((to - from) * i) / 40); i ? g.lineTo(...p) : g.moveTo(...p); } g.strokeStyle = `rgba(255,255,255,${alpha})`; g.lineWidth = w; g.stroke(); };
  function draw() {
    if (gl && cv.width) {
      gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.uniform1f(U.yaw, yaw + drag); gl.uniform1f(U.pit, pit); gl.uniform1f(U.asp, cv.width / cv.height); gl.uniform1f(U.px, cv.height / 190); gl.uniform1f(U.t, clock);
      gl.uniform4fv(U.hit, hits.flat());
      gl.uniform1f(U.solid, 1); gl.colorMask(false, false, false, false); gl.depthMask(true); gl.drawArrays(gl.POINTS, 0, COUNT);
      gl.uniform1f(U.solid, 0); gl.colorMask(true, true, true, true); gl.depthMask(false); gl.drawArrays(gl.POINTS, 0, COUNT); gl.depthMask(true);
    }
    g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
    for (let i = 0; i < N; i++) for (const [el, p, side] of [[ins[i], ENTER[i], -1], [outs[i], LEAVE[i], 1]]) {
      const a = edge(el, side), b = spot(p), c = side < 0 ? curve(a, b) : curve(b, a); line(c, 0, 1, i === now ? .3 : .11, 1);
      g.beginPath(); g.arc(b[0], b[1], 2.2, 0, 7); g.fillStyle = `rgba(255,255,255,${i === now ? .9 : .35})`; g.fill();
      if (i !== now) continue; const e = clock - t0, k = side < 0 ? e / .9 : (e - 1.9) / .9;
      if (k > 0 && k < 1.25) { line(c, Math.max(0, k - .25), Math.min(1, k), .95, 2); if (k < 1) { const h = c(k); g.beginPath(); g.arc(h[0], h[1], 3.4, 0, 7); g.fillStyle = "#fff"; g.fill(); } }
    }
  }
  // one story: it comes in, the brain takes it in, and something useful comes out
  const tell = (i) => {
    now = i; t0 = clock; story = 0; const text = ins[i].dataset.say, say = box.querySelector(".br-say");
    ins.forEach((el, n) => { el.classList.toggle("on", n === i); el.setAttribute("aria-pressed", n === i); }); outs.forEach((el) => el.classList.remove("on"));
    if (say) { say.classList.remove("in"); say.offsetWidth; say.textContent = text; say.classList.add("in"); }
    if (still()) { outs[i].classList.add("on"); draw(); }
  };
  const tick = (t) => {
    const dt = Math.min(.05, (t - last) / 1000 || 0); last = t; requestAnimationFrame(tick);
    if (!seen || document.hidden) return;
    const on = !still(), moving = hits.some((h) => h[3] >= 0);
    if (!on && !moving && !pull) return;
    clock += dt; if (on) { yaw = -1.12 + Math.sin(clock * .22) * .34; pit = .1 + Math.sin(clock * .31) * .04; }
    if (!pull) drag *= Math.exp(-dt * 1.6);
    hits.forEach((h) => { if (h[3] >= 0 && (h[3] += dt) > 1.8) h[3] = -1; });
    if (on) { const e = clock - t0;
      if (story === 0 && e > .85) { story = 1; hit(ENTER[now]); }
      if (story === 1 && e > 1.85) { story = 2; hit(LEAVE[now]); }
      if (story === 2 && e > 2.7) { story = 3; outs[now].classList.add("on"); }
      if (story === 3 && e > 6.2) tell((now + 1) % N); }
    draw();
  };
  ins.forEach((el, i) => (el.onclick = () => tell(i)));
  // drag to turn it
  let x0 = 0, d0 = 0;
  pad.onpointerdown = (e) => { pull = 1; x0 = e.clientX; d0 = drag; pad.setPointerCapture(e.pointerId); };
  pad.onpointermove = (e) => { if (pull) { drag = d0 + (e.clientX - x0) * .008; if (still()) draw(); } };
  pad.onpointerup = pad.onpointercancel = () => (pull = 0);
  new ResizeObserver(size).observe(box); size(); tell(0);
  new IntersectionObserver(([e]) => (seen = e.isIntersecting)).observe(box);
  requestAnimationFrame(tick);
})();

/* The same question asked from three places: pick one, or let it move on by itself until you do. */
(function () {
  const tabs = [...document.querySelectorAll("[data-mind]")], win = document.getElementById("mw"); if (!tabs.length) return;
  const scenes = [...win.querySelectorAll(".fd-sc")], calm = matchMedia("(prefers-reduced-motion: reduce)").matches; let at = -1, own = false, timer = 0;
  const show = (n) => {
    if (n === at) return; at = n; tabs.forEach((t, i) => { t.setAttribute("aria-selected", i === n); t.tabIndex = i === n ? 0 : -1; });
    scenes.forEach((s, i) => s.classList.toggle("is-on", i === n)); win.setAttribute("aria-labelledby", tabs[n].id);
    win.querySelector("[data-c1]").textContent = scenes[n].dataset.w1; win.querySelector("[data-c2]").textContent = scenes[n].dataset.w2;
  };
  tabs.forEach((t, i) => { t.onclick = () => { own = true; show(i); };
    t.onkeydown = (e) => { const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); own = true; const k = (i + d + tabs.length) % tabs.length; tabs[k].focus(); show(k); } }; });
  new IntersectionObserver(([e]) => { clearInterval(timer); if (!e.isIntersecting) return; if (at < 0) show(0);
    if (!calm) timer = setInterval(() => own || document.hidden || document.body.classList.contains("still") || show((at + 1) % tabs.length), 6500); }, { threshold: .35 }).observe(win);
})();
