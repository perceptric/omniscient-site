/* The logo on the Omniscience page, in space: its 21 squares as polished tiles on a gentle curve, lit by a moving nebula,
   with stardust going round. Drawn with WebGL2 and no library. What comes in on the left sends a ripple of light through
   the tiles, and what it leads to lights up on the right. Without WebGL2 the picture in assets/img/web/cosmos.webp stays.
   Reduced motion and the pause button stop everything that moves by itself. */
(function () {
  const box = document.getElementById("brain");
  if (!box) return;
  const $$ = (s, el = box) => [...el.querySelectorAll(s)];
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const still = () => calm || document.body.classList.contains("still");

  /* ---- the shape ---- */
  // the logo's own grid: 7 by 7, every other square, inside a diamond
  const GAP = .28, HALF = .128, DEEP = .075, BEND = 3.1, CAM = 5, FIT = .84, DUST = 5200;
  const tiles = []; for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) if (!((i + j) & 1) && Math.abs(i) + Math.abs(j) <= 4) tiles.push(i * GAP, j * GAP);
  // one tile: a cube with soft edges and slightly cushioned faces, so light rolls over it
  const mesh = [], idx = [];
  { const R = .034, I = HALF - R, D = [HALF, HALF, DEEP], c = [0, 1, 2, 3, 4, 5].map((k) => Math.tan((k / 5) * Math.PI / 4)), ax = [...c.map((v) => -I - R * v).reverse(), -I / 3, I / 3, ...c.map((v) => I + R * v)], n = ax.length;
    for (let f = 0; f < 6; f++) { const o = mesh.length / 6, d = f >> 1, s = f & 1 ? -1 : 1;
      for (const u of ax) for (const v of ax) {
        const q = [0, 0, 0]; q[d] = s * HALF; q[(d + 1) % 3] = u * s; q[(d + 2) % 3] = v; q[2] -= Math.sign(q[2]) * Math.min(Math.abs(q[2]), HALF - DEEP);
        const m = q.map((a, k) => Math.max(R - D[k], Math.min(D[k] - R, a))), e = q.map((a, k) => a - m[k]), l = Math.hypot(...e), w = e.map((a) => a / l), b = q.map((a, k) => w[k] + (m[k] / D[k]) * .2), h = Math.hypot(...b);
        mesh.push(...w.map((a, k) => m[k] + a * R), ...b.map((a) => a / h)); }
      for (let i = 0; i < n - 1; i++) for (let j = 0; j < n - 1; j++) { const a = o + i * n + j; idx.push(a, a + n, a + 1, a + 1, a + n, a + n + 1); } } }
  const dust = [];
  { let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < DUST; i++) { const k = r(); dust.push(1.24 + Math.pow(k, 1.7) * 1.7 + (r() - .5) * .08, r() * 6.2832, (r() + r() - 1) * .07 * (1 + k), r()); } }

  /* ---- drawing ---- */
  const make = (c) => { const e = document.createElement("canvas"); e.className = c; e.setAttribute("aria-hidden", "true"); return e; };
  const cv = make("br-gl"), glow = make("br-glow"), fx = make("br-fx"), g = fx.getContext("2d"), gg = glow.getContext("2d");
  const gl = cv.getContext("webgl2", { alpha: true, premultipliedAlpha: true, antialias: true });
  const pad = box.querySelector(".br-c"); box.prepend(fx); if (gl) { box.classList.add("br-live"); box.prepend(cv, glow); }
  const TURN = `uniform float yaw, pit, t; uniform vec2 cen, sc; uniform vec4 hit[4];
  vec3 turn(vec3 a){ float c=cos(yaw), s=sin(yaw); a=vec3(c*a.x+s*a.z,a.y,-s*a.x+c*a.z); c=cos(pit); s=sin(pit); return vec3(a.x,c*a.y-s*a.z,s*a.y+c*a.z); }
  vec4 put(vec3 a){ return vec4(cen+a.xy*sc*(${CAM.toFixed(1)}/(${CAM.toFixed(1)}-a.z)),-a.z*.25,1.); }`;
  const TILE_V = `#version 300 es
  in vec3 p, n; in vec2 c; ${TURN} out vec3 N, V, Q; out float w;
  void main(){
    w=0.; for(int i=0;i<4;i++) if(hit[i].w>=0.){ float d=distance(c,hit[i].xy)-hit[i].w*1.55; w+=exp(-d*d*26.)*(1.-smoothstep(1.,1.7,hit[i].w)); }
    float R=${BEND.toFixed(1)}; vec3 z=normalize(vec3(c,R)), x=normalize(vec3(z.z,0.,-z.x)), y=cross(z,x); mat3 b=mat3(x,y,z);
    vec3 a=turn(z*(R+w*.12)-vec3(0.,0.,R-.12)+b*p); N=turn(b*n); V=normalize(vec3(0.,0.,${CAM.toFixed(1)})-a); Q=vec3(p.xy,p.z); gl_Position=put(a);
  }`;
  const TILE_F = `#version 300 es
  precision highp float; in vec3 N, V, Q; in float w; uniform float t; out vec4 o;
  float h(vec3 p){ return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453); }
  float noise(vec3 p){ vec3 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
    return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z); }
  // the sky the tiles reflect: a violet and blue nebula, a soft window of light and a bright band that drifts past
  vec3 sky(vec3 d){
    float a=noise(d*1.7+vec3(0.,t*.05,3.)), b=noise(d*3.3+vec3(t*.04,7.,0.));
    vec3 c=mix(vec3(.02,.022,.06),vec3(.27,.2,.78),smoothstep(.4,.9,a)); c+=vec3(.85,.3,.66)*pow(b,3.)*.75; c+=vec3(.12,.5,.95)*smoothstep(.55,.9,noise(d*2.2+9.))*.5;
    float s=dot(d,normalize(vec3(-.5,.62,.6))); c+=vec3(1.,.985,1.)*smoothstep(.7,.95,s)*1.7;
    float q=d.x*.75+d.y*.66+sin(t*.35)*.55; c+=vec3(.86,.92,1.)*(exp(-pow((q-.12)*6.5,2.))*1.25+exp(-pow((q+.5)*11.,2.))*.9+exp(-pow((q-.62)*9.,2.))*.7);
    c+=vec3(.5,.6,1.)*smoothstep(-.35,-.95,d.y)*.7; return c; }
  void main(){
    vec3 n=normalize(N), v=normalize(V), r=reflect(-v,n); float f=pow(1.-max(dot(n,v),0.),3.);
    vec3 c=sky(r)*mix(.82,1.35,f)+vec3(.2,.21,.27)*max(dot(n,normalize(vec3(-.4,.7,.7))),0.);
    c*=mix(vec3(1.),.72+.5*cos(6.283*(dot(n,v)*.9+vec3(0.,.12,.27))+r.y*2.),.3); // a thin oil-film tint
    c*=mix(.35,1.,smoothstep(-.08,.03,Q.z)); // darker down in the gaps
    c+=w*(vec3(.85,.9,1.)*.95+f*.6); c=c/(1.+c*.32); o=vec4(pow(clamp(c,0.,1.),vec3(.88)),1.);
  }`;
  const DUST_V = `#version 300 es
  in vec4 s; ${TURN} uniform float px; out vec4 c;
  void main(){
    float a=s.y+t*.16/pow(s.x,1.5), e=.3; vec3 p=vec3(cos(a)*s.x,s.z,sin(a)*s.x);
    p=vec3(p.x,cos(e)*p.y-sin(e)*p.z,sin(e)*p.y+cos(e)*p.z); float k=-.3; p=vec3(cos(k)*p.x-sin(k)*p.y,sin(k)*p.x+cos(k)*p.y,p.z);
    float y=yaw*.25; p=vec3(cos(y)*p.x+sin(y)*p.z,p.y,-sin(y)*p.x+cos(y)*p.z);
    gl_Position=put(p); gl_PointSize=px*(1.1+1.7*pow(s.w,10.))*(${CAM.toFixed(1)}/(${CAM.toFixed(1)}-p.z));
    float l=(.45+.55*fract(s.w*7.))*1.25*(.7+.3*sin(t*1.7+s.w*40.))*(1.-smoothstep(2.2,3.2,s.x))*smoothstep(1.18,1.3,s.x)*mix(1.,.1,smoothstep(.1,.8,p.z));
    c=vec4(mix(vec3(.62,.66,1.),mix(vec3(1.),vec3(.95,.72,1.),step(.6,fract(s.w*13.))),fract(s.w*5.)),l);
  }`;
  const DUST_F = `#version 300 es
  precision mediump float; in vec4 c; out vec4 o; void main(){ float d=length(gl_PointCoord-.5)*2., a=c.a*(1.-smoothstep(.35,1.,d)); o=vec4(c.rgb*a,a*.4); }`;
  let W = 1, H = 1, dpr = 1, rad = 1, mid = [0, 0]; const kit = [];
  if (gl) {
    const program = (vs, fs, names) => { const pr = gl.createProgram();
      for (const [k, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const h = gl.createShader(k); gl.shaderSource(h, s); gl.compileShader(h); gl.attachShader(pr, h); }
      names.forEach((n, i) => gl.bindAttribLocation(pr, i, n)); gl.linkProgram(pr); const U = {}; for (const n of ["yaw", "pit", "t", "cen", "sc", "hit", "px"]) U[n] = gl.getUniformLocation(pr, n);
      const va = gl.createVertexArray(); gl.bindVertexArray(va); return { pr, U, va }; };
    const load = (a, type = gl.ARRAY_BUFFER) => { gl.bindBuffer(type, gl.createBuffer()); gl.bufferData(type, a, gl.STATIC_DRAW); };
    const at = (i, n, stride, off) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, gl.FLOAT, false, stride, off); };
    kit.push(program(TILE_V, TILE_F, ["p", "n", "c"])); load(new Float32Array(mesh)); at(0, 3, 24, 0); at(1, 3, 24, 12);
    load(new Float32Array(tiles)); at(2, 2, 8, 0); gl.vertexAttribDivisor(2, 1); load(new Uint16Array(idx), gl.ELEMENT_ARRAY_BUFFER);
    kit.push(program(DUST_V, DUST_F, ["s"])); load(new Float32Array(dust)); at(0, 4, 16, 0);
    gl.enable(gl.DEPTH_TEST); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  }

  /* ---- what comes in and what it leads to ---- */
  const ins = $$(".br-in>*"), outs = $$(".br-out>*"), N = ins.length;
  const tall = () => innerWidth < 1000;
  // the tile each line ends on: down the two sides, or along the top and bottom on a phone
  const ENTER = () => tall() ? [[-1, 3], [1, 3], [-2, 2], [2, 2]] : [[-2, 2], [-3, 1], [-3, -1], [-2, -2]];
  const LEAVE = () => tall() ? [[-1, -3], [1, -3], [-2, -2], [2, -2]] : [[2, 2], [3, 1], [3, -1], [2, -2]];
  let yaw = 0, drag = 0, pull = 0, pit = 0, now = -1, t0 = 0, story = 0, seen = false, last = 0, clock = 0;
  const hits = [[0, 0, 0, -1], [0, 0, 0, -1], [0, 0, 0, -1], [0, 0, 0, -1]]; let next = 0;
  const hit = (p) => { hits[next] = [p[0] * GAP, p[1] * GAP, 0, 0]; next = (next + 1) % 4; };
  const pose = () => { yaw = Math.sin(clock * .33 - .5) * .36; pit = Math.sin(clock * .27 + .9) * .13; };
  const spot = ([i, j], ex = 0, ey = 0) => { // where a tile is on the stage
    let x = i * GAP, y = j * GAP, z = BEND; const l = Math.hypot(x, y, z), far = BEND + DEEP; x = (x / l) * far + ex; y = (y / l) * far + ey; z = (z / l) * far - BEND + .12;
    const Y = yaw + drag; let c = Math.cos(Y), s = Math.sin(Y); const a = c * x + s * z, d = -s * x + c * z; c = Math.cos(pit); s = Math.sin(pit); const b = c * y - s * d, k = CAM / (CAM - (s * y + c * d));
    return [mid[0] + a * k * rad, mid[1] - b * k * rad]; };
  const size = () => {
    dpr = Math.min(2, devicePixelRatio || 1); W = box.clientWidth; H = box.clientHeight; const r = pad.getBoundingClientRect(), o = box.getBoundingClientRect();
    mid = [r.left - o.left + r.width / 2, r.top - o.top + r.height / 2]; rad = Math.min(r.width, r.height) / 2 * FIT;
    for (const c of [fx, cv]) { c.width = W * dpr; c.height = H * dpr; } glow.width = 160; glow.height = Math.max(1, Math.round((160 * H) / W)); draw(); };
  const edge = (el, side) => { const r = el.getBoundingClientRect(), o = box.getBoundingClientRect();
    return tall() ? [r.left - o.left + r.width / 2, side < 0 ? r.bottom - o.top : r.top - o.top] : [side < 0 ? r.right - o.left : r.left - o.left, r.top - o.top + r.height / 2]; };
  const curve = (a, b) => { const q = tall(), m = q ? [a[0], (a[1] + b[1]) / 2] : [(a[0] + b[0]) / 2, a[1]], n = q ? [b[0], (a[1] + b[1]) / 2] : [(a[0] + b[0]) / 2, b[1]];
    return (t) => { const q = 1 - t, f = (i) => q * q * q * a[i] + 3 * q * q * t * m[i] + 3 * q * t * t * n[i] + t * t * t * b[i]; return [f(0), f(1)]; }; };
  const line = (c, from, to, alpha, w) => { if (to <= from) return; g.beginPath(); for (let i = 0; i <= 40; i++) { const p = c(from + ((to - from) * i) / 40); i ? g.lineTo(...p) : g.moveTo(...p); } g.strokeStyle = `rgba(255,255,255,${alpha})`; g.lineWidth = w; g.stroke(); };
  // a four-pointed glint on a tile's corner
  const glint = ([x, y], r, a) => { if (a < .02) return; g.save(); g.translate(x, y); g.globalCompositeOperation = "lighter"; const c = g.createRadialGradient(0, 0, 0, 0, 0, r * .5); c.addColorStop(0, `rgba(225,230,255,${a * .8})`); c.addColorStop(1, "rgba(150,160,255,0)"); g.fillStyle = c; g.fillRect(-r, -r, r * 2, r * 2);
    g.fillStyle = `rgba(255,255,255,${a})`; g.beginPath(); for (let i = 0; i < 8; i++) { const q = (i * Math.PI) / 4, d = i & 1 ? r * .055 : i % 4 ? r : r * .72; g.lineTo(Math.cos(q) * d, Math.sin(q) * d); } g.fill(); g.restore(); };
  const GLINTS = [[-1, 3, 0], [3, 1, 2.1], [-2, -2, 4.4], [2, 2, 5.6], [0, 0, 3.2]];
  function draw() {
    if (gl && cv.width) {
      gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      kit.forEach(({ pr, U, va }, i) => { gl.useProgram(pr); gl.bindVertexArray(va);
        gl.uniform1f(U.yaw, yaw + drag); gl.uniform1f(U.pit, pit); gl.uniform1f(U.t, clock); gl.uniform2f(U.cen, (mid[0] / W) * 2 - 1, 1 - (mid[1] / H) * 2); gl.uniform2f(U.sc, (rad * 2) / W, (rad * 2) / H);
        if (i) { gl.uniform1f(U.px, dpr * Math.max(1, rad / 190)); gl.enable(gl.BLEND); gl.depthMask(false); gl.drawArrays(gl.POINTS, 0, DUST); gl.depthMask(true); gl.disable(gl.BLEND); }
        else { gl.uniform4fv(U.hit, hits.flat()); gl.drawElementsInstanced(gl.TRIANGLES, idx.length, gl.UNSIGNED_SHORT, 0, tiles.length / 2); } });
      gg.clearRect(0, 0, glow.width, glow.height); gg.drawImage(cv, 0, 0, glow.width, glow.height);
    }
    g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H); const en = ENTER(), le = LEAVE();
    for (let i = 0; i < N; i++) for (const [el, p, side] of [[ins[i], en[i], -1], [outs[i], le[i], 1]]) {
      const a = edge(el, side), b = spot(p, tall() ? 0 : side * HALF, tall() ? -side * HALF : 0), c = side < 0 ? curve(a, b) : curve(b, a); line(c, 0, 1, i === now ? .34 : .13, 1);
      if (i !== now) continue; const e = clock - t0, k = side < 0 ? e / .9 : (e - 1.9) / .9;
      if (k > 0 && k < 1.25) { line(c, Math.max(0, k - .25), Math.min(1, k), .95, 2); if (k < 1) glint(c(k), 15, 1); }
    }
    if (gl) for (const [i, j, o] of GLINTS) glint(spot([i, j], HALF * .8, HALF * .8), rad * .17, Math.pow(Math.max(0, Math.sin(clock * .8 + o)), 7));
  }
  // one story: it comes in, the logo takes it in, and something useful comes out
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
    clock += dt; if (on) pose();
    if (!pull) drag *= Math.exp(-dt * 1.6);
    hits.forEach((h) => { if (h[3] >= 0 && (h[3] += dt) > 1.8) h[3] = -1; });
    if (on) { const e = clock - t0;
      if (story === 0 && e > .85) { story = 1; hit(ENTER()[now]); }
      if (story === 1 && e > 2.7) { story = 3; outs[now].classList.add("on"); }
      if (story === 3 && e > 6.2) tell((now + 1) % N); }
    draw();
  };
  ins.forEach((el, i) => (el.onclick = () => tell(i)));
  // drag to turn it
  let x0 = 0, d0 = 0;
  pad.onpointerdown = (e) => { pull = 1; x0 = e.clientX; d0 = drag; pad.setPointerCapture(e.pointerId); };
  pad.onpointermove = (e) => { if (pull) { drag = d0 + (e.clientX - x0) * .008; if (still()) draw(); } };
  pad.onpointerup = pad.onpointercancel = () => (pull = 0);
  pose(); new ResizeObserver(size).observe(box); size(); tell(0);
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
