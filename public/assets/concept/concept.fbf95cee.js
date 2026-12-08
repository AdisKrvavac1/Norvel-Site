/* Norvel — Concept A "Daylight": gradients, hero UI, bento micro-animations, tabs, reveal. */
(() => {
  const qs = new URLSearchParams(location.search), FIX = parseFloat(qs.get("t"));
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));

  /* nav */
  const nav = $("#nav");
  const onScroll = () => nav.classList.toggle("solid", scrollY > 20);
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
  const setMenu = o => { nav.classList.toggle("open", o); document.documentElement.classList.toggle("lock", o); $("#burger").setAttribute("aria-expanded", o); };
  $("#burger").addEventListener("click", () => setMenu(!nav.classList.contains("open")));
  $$("#mnav a").forEach(a => a.addEventListener("click", () => setMenu(false)));
  addEventListener("resize", () => { if (innerWidth > 760) setMenu(false); });

  /* moving mesh gradients (low-res canvas, upscaled = free blur) */
  const PAL = ["#9fd8ff", "#c8f03c", "#6ef2c9", "#d4c2ff", "#e9ff7a"];
  const grads = $$(".gcv").map(cv => ({ cv, cx: cv.getContext("2d"), vis: true }));
  const sizeG = g => { g.cv.width = Math.max(8, Math.ceil(g.cv.clientWidth / 6)); g.cv.height = Math.max(8, Math.ceil(g.cv.clientHeight / 6)); };
  grads.forEach(sizeG);
  const B = [[.15, .3, .7, 0], [.55, .2, .6, 1.3], [.85, .5, .65, 2.1], [.4, .8, .6, 3.2], [.95, .1, .5, 4.4]];
  function grad(g, t) {
    const { cv, cx } = g, w = cv.width, h = cv.height;
    cx.fillStyle = PAL[0]; cx.fillRect(0, 0, w, h);
    B.forEach(([x, y, r, ph], i) => {
      const X = w * (x + .12 * Math.sin(t * .35 + ph)), Y = h * (y + .18 * Math.cos(t * .28 + ph * 1.3)), R = w * r;
      const gr = cx.createRadialGradient(X, Y, 0, X, Y, R), c = PAL[(i + 1) % 5];
      gr.addColorStop(0, c); gr.addColorStop(1, c + "00"); cx.fillStyle = gr; cx.fillRect(0, 0, w, h);
    });
  }
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(en => { const g = grads.find(x => x.cv === en.target); if (g) g.vis = en.isIntersecting; }));
    grads.forEach(g => io.observe(g.cv));
  }

  /* "fractal glass" WebGL backgrounds (Norvel palette). ~4 KB of code instead of video:
     no download, sharp at any DPR, paused off-screen. Each .glcv gets its own instance;
     the parent's data-* picks palette (data-pal), structure (data-geo), readability mask (data-mk). */
  const mkGlass = cv => {
    const gl = cv.getContext("webgl", { antialias: false, alpha: false, powerPreference: "low-power" });
    if (!gl) { cv.parentNode.classList.add("noglass"); return null; }
    const VS = "attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}";
    const FS = `precision highp float;
uniform vec2 R,LC;uniform float T,S,D,M,MODE,GEO,MK,AMP,ANG;uniform vec3 CA,CB;
const float TAU=6.2831853;
vec3 h(float r,float g,float b){return vec3(r,g,b)/255.;}
vec3 pal2(float s){s=fract(s);vec3 K=vec3(5.,8.,13.)/255.,W=vec3(1.);
 float P[13];vec3 C[13];
 P[0]=.0;C[0]=K;P[1]=.12;C[1]=mix(K,CA,.18);P[2]=.22;C[2]=mix(K,CA,.5);P[3]=.3;C[3]=CA;P[4]=.37;C[4]=mix(CA,W,.62);P[5]=.44;C[5]=mix(K,CA,.3);
 P[6]=.54;C[6]=K;P[7]=.62;C[7]=mix(K,CB,.22);P[8]=.7;C[8]=mix(K,CB,.6);P[9]=.77;C[9]=CB;P[10]=.84;C[10]=mix(CB,W,.66);P[11]=.92;C[11]=mix(K,CB,.3);P[12]=1.;C[12]=K;
 vec3 c=K;for(int i=0;i<12;i++){if(s>=P[i]&&s<=P[i+1])c=mix(C[i],C[i+1],(s-P[i])/(P[i+1]-P[i]));}return c;}
vec3 pal(float s){if(MODE>.5)return pal2(s);s=fract(s);
 float P[14];vec3 C[14];
 P[0]=.0;C[0]=h(5.,8.,13.);P[1]=.1;C[1]=h(11.,20.,32.);P[2]=.2;C[2]=h(19.,37.,54.);P[3]=.28;C[3]=h(29.,58.,69.);
 P[4]=.36;C[4]=h(12.,24.,34.);P[5]=.44;C[5]=h(7.,11.,16.);P[6]=.52;C[6]=h(26.,42.,28.);P[7]=.59;C[7]=h(78.,122.,18.);
 P[8]=.66;C[8]=h(166.,224.,30.);P[9]=.72;C[9]=h(203.,255.,58.);P[10]=.78;C[10]=h(236.,255.,180.);P[11]=.84;C[11]=h(143.,207.,42.);
 P[12]=.91;C[12]=h(32.,54.,30.);P[13]=1.;C[13]=h(5.,8.,13.);
 vec3 c=C[0];for(int i=0;i<13;i++){if(s>=P[i]&&s<=P[i+1])c=mix(C[i],C[i+1],(s-P[i])/(P[i+1]-P[i]));}return c;}
float hash(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}
void main(){
 vec2 px=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y),q=px,cc=LC*R;
 float cs=cos(ANG),sn=sin(ANG),aa=0.;
 /* GEO 0: vertical reeds · 1: angled reeds · 2: concentric fluted lens around C */
 if(GEO>1.5){vec2 d=px-cc;aa=atan(d.y,d.x);q=vec2(length(d),aa*R.y/TAU);}
 else if(GEO>.5){vec2 d=px-R*.5;q=vec2(cs*d.x+sn*d.y,-sn*d.x+cs*d.y)+R*.5;}
 float st=S*D,idx=floor(q.x/st),f=(q.x-idx*st)/st;
 vec2 P=vec2((idx+.5+(f-.5)*.5)*st,q.y-f*S*1.75*D);
 if(GEO>1.5){float a2=aa+(f-.5)*.16;P=cc+vec2(cos(a2),sin(a2))*P.x;}
 else if(GEO>.5){vec2 d=P-R*.5;P=vec2(cs*d.x-sn*d.y,sn*d.x+cs*d.y)+R*.5;}
 float U=P.x/R.x,V=P.y/R.y;
 float sh=.80+.32*pow(f,1.6)-.18*exp(-pow(f/.06,2.))+.10*exp(-pow((f-.93)/.04,2.));
 float p=TAU*T;
 float wu=U+(.06*sin(1.8*V*TAU/2.+p)+.03*sin(5.1*U+3.2*V-2.*p))*AMP;
 float wv=V+(.04*cos(2.4*U*TAU/2.-p)+.02*sin(3.9*V-3.1*U+2.*p))*AMP;
 float s=.62*wu-.52*wv+.09*sin(2.6*wv+1.7*wu+p)+.05*sin(p)+.62;
 vec2 uv=px/R;
 /* keep the copy readable: darker where the text sits (left on desktop, top on mobile) */
 float rd=M>.5?mix(MODE>.5?.26:.32,1.,smoothstep(.55,1.,uv.y)):(MODE>.5?mix(.16,1.,smoothstep(.3,.86,uv.x)):mix(.2,1.,smoothstep(.18,.72,uv.x)));
 if(MK>.5){float e=length((uv-vec2(.5,.5))*(M>.5?vec2(.9,1.35):vec2(1.25,2.1)));rd=mix(.2,1.,smoothstep(.12,.66,e));}
 vec3 col=pal(s)*sh*rd;
 col+=(hash(px+fract(T*61.)*500.)-.5)*.05;
 gl_FragColor=vec4(col,1.);}`;
    const sh = (t, src) => { const o = gl.createShader(t); gl.shaderSource(o, src); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(o); return o; };
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    const U = n => gl.getUniformLocation(pr, n), uR = U("R"), uT = U("T"), uS = U("S"), uD = U("D"), uM = U("M"), uMODE = U("MODE"), uCA = U("CA"), uCB = U("CB"),
      uGEO = U("GEO"), uMK = U("MK"), uAMP = U("AMP"), uANG = U("ANG"), uC = U("LC");
    const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255);
    const host = cv.parentNode, ds = host.dataset, geo = +ds.geo || 0, period = +ds.period || 12, still = ds.still === "1";
    let drawn = false;
    gl.uniform1f(uGEO, geo); gl.uniform1f(uMK, +ds.mk || 0); gl.uniform1f(uANG, +ds.ang || 0); gl.uniform2f(uC, .5, .5);
    let ca = null, cb = null, ta = null, tb = null;
    const setPal = str => { const [a, b] = str.split(","); ta = hx(a); tb = hx(b); if (!ca) { ca = ta.slice(); cb = tb.slice(); } };
    if (ds.pal) { setPal(ds.pal); gl.uniform1f(uMODE, 1); } else gl.uniform1f(uMODE, 0);
    /* interaction state: refraction surge (kick), lens centre following the pointer (ptr) */
    let amp = 1, cx = .5, cy = .5, px = null, py = null, prevT = 0, dpr = 1, vis = true;
    const size = () => { dpr = Math.min(devicePixelRatio || 1, 1.5); cv.width = Math.round(cv.clientWidth * dpr); cv.height = Math.round(cv.clientHeight * dpr); gl.viewport(0, 0, cv.width, cv.height); };
    size(); addEventListener("resize", size);
    if ("IntersectionObserver" in window) new IntersectionObserver(([en]) => { vis = en.isIntersecting; }).observe(cv);
    host.classList.add("on");
    host.glass = { setPal, kick: (k = 2.4) => { amp = k; }, ptr: (x, y) => { px = x; py = y; } };
    return (t, force) => {
      if (!vis && !force) return;
      /* inner-page headers: one quiet still frame, redrawn only on resize */
      if (still && drawn && !force) return;
      drawn = true;
      const dt = force ? 1 : Math.min(.1, Math.max(0, t - prevT)); prevT = t;
      const k = 1 - Math.exp(-dt * 3.2);
      amp += (1 - amp) * (1 - Math.exp(-dt * 1.4));
      if (ca) { for (let i = 0; i < 3; i++) { ca[i] += (ta[i] - ca[i]) * k; cb[i] += (tb[i] - cb[i]) * k; } gl.uniform3fv(uCA, ca); gl.uniform3fv(uCB, cb); }
      if (geo > 1.5) {
        const ix = px == null ? .5 + .2 * Math.sin(t * .23) : px, iy = px == null ? .5 + .16 * Math.cos(t * .19) : py;
        const kk = 1 - Math.exp(-dt * 2.4); cx += (ix - cx) * kk; cy += (iy - cy) * kk; gl.uniform2f(uC, cx, cy);
      }
      gl.uniform2f(uR, cv.width, cv.height); gl.uniform1f(uT, (t / period) % 1); gl.uniform1f(uS, (innerWidth < 760 ? 30 : 44) * (+ds.st || 1));
      gl.uniform1f(uAMP, amp); gl.uniform1f(uD, dpr); gl.uniform1f(uM, innerWidth < 760 ? 1 : 0); gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
  };
  const GLS = $$(".glcv").map(cv => { try { return mkGlass(cv); } catch (err) { console.error(err); cv.parentNode.classList.add("noglass"); return null; } }).filter(Boolean);
  const GLASS = GLS.length ? (t, force) => GLS.forEach(g => g(t, force)) : null;

  const HERO = $("#site") ? (() => {
  /* hero UI (8 s loop) */
  const site = $("#site"), cur = $("#cur"), pg = $("#pg"), dep = $("#dep"), rings = $("#rings"), th = $("#th");
  const RV = [98, 100, 100, 100];
  rings.innerHTML = RV.map(() => `<div class="ring"><svg width="46" height="46"><circle cx="23" cy="23" r="19" fill="none" stroke="#e3e7ec" stroke-width="4"/><circle class="rr" cx="23" cy="23" r="19" fill="none" stroke="#0b0e13" stroke-width="4" stroke-linecap="round" stroke-dasharray="0 120"/></svg><b>0</b></div>`).join("");
  th.innerHTML = "<i></i>".repeat(12);
  const ringEls = [...rings.children], thEls = [...th.children];
  const PTS = [[40, 60], [300, 40], [120, 110], [260, 190], [200, 250]];
  function hero(t) {
    const k = t % 8;
    site.classList.toggle("on", k > 2.2 && k < 7.6);
    const p = PTS[Math.min(4, Math.floor(k / 1.6))]; cur.style.transform = `translate(${p[0]}px,${p[1]}px)`;
    const pr = clamp((k - 3) / 2); pg.style.width = pr * 100 + "%"; dep.classList.toggle("done", pr >= 1);
    ringEls.forEach((r, i) => {
      const v = Math.round(RV[i] * clamp((k - 4.6 - i * .15) / 1)), c = r.querySelector(".rr");
      c.setAttribute("stroke-dasharray", `${(v / 100 * 119.4).toFixed(1)} 120`); c.setAttribute("stroke", v >= 98 ? "#6f9112" : "#0b0e13");
      r.querySelector("b").textContent = v;
    });
    const lit = Math.floor(clamp((k - .4) * 8, 0, 12));
    thEls.forEach((el, i) => { el.className = k > 2 && k < 7.8 ? (i === 4 ? "pick" : "dim") : (i < lit ? "" : "dim"); });
  }

  return hero;
  })() : null;

  const BENTO = $("#marks") ? (() => {
  /* bento */
  const SH = ['<circle cx="12" cy="12" r="10"/>', '<rect x="2" y="2" width="20" height="20" rx="5"/>', '<path d="M12 2l10 20H2z"/>', '<path d="M2 22V2l20 20z"/>',
    '<path d="M2 12a10 10 0 0120 0z"/><path d="M2 14h20v8H2z"/>', '<path d="M2 2h9v9H2zM13 13h9v9h-9z"/>',
    '<path d="M0 6.5 6.6 22H0zM15 13 8.6 0H15zM15 22H9.4L0 0h5.7z" transform="translate(4 1)"/>', '<circle cx="8" cy="12" r="6"/><circle cx="16" cy="12" r="6"/>'];
  const marks = $("#marks"); marks.innerHTML = SH.map(s => `<i><svg viewBox="0 0 24 24" fill="#0b0e13">${s}</svg></i>`).join("");
  const markEls = [...marks.children];
  const frames = $("#frames"); frames.innerHTML = [0, 1, 2].map(() => '<div class="frm"><i class="h"></i><i></i><i style="width:60%"></i><i class="g"></i><i style="width:40%"></i></div>').join("");
  const frmEls = [...frames.children];
  const CODE = ['<span class="k">const</span> hero = {', '  title: <span class="s">"Senior design."</span>,', '  cms: <span class="s">"case-studies"</span>,', '  motion: <span class="k">true</span>,', '};', '<span class="k">webflow</span>.publish(<span class="s">"prod"</span>)'];
  const code = $("#code"), pub = $("#pub"), fan = $("#fan"), ch = $("#ch"), rev = $("#rev");
  $("#rows").innerHTML = [["Acme Studio", "€2,400"], ["Harbor Café", "€860"], ["Lumen Labs", "€5,100"], ["North & Co", "€1,750"]]
    .map((r, i) => `<div class="row" style="animation-delay:${i * .35}s"><span>${r[0]}</span><span>${r[1]}<em>Paid</em></span></div>`).join("");
  const P = [90, 82, 86, 70, 74, 58, 62, 44, 40, 30, 26, 14];
  const aig = $("#aig"), AIC = ["#c8f03c", "#9fd8ff", "#6ef2c9", "#d4c2ff", "#ffd36e", "#0b0e13", "#c8f03c", "#9fd8ff", "#6ef2c9", "#d4c2ff"];
  aig.innerHTML = AIC.map((c, i) => `<i style="--c:${c}"><b></b><u></u><s></s></i>`).join("");
  const aiT = [...aig.children], aitype = $("#aitype"), aibar = $("#aibar"), aistat = $("#aistat"), aicur = $("#aicur"), aiok = $("#aiok");
  const BRIEF = "Rebrand + website for a fintech startup";
  function aiScene(t) {
    const k = t % 8, out = k > 7.5, sg = (a, b) => Math.max(0, Math.min(1, (k - a) / (b - a)));
    aitype.textContent = out ? "" : BRIEF.slice(0, Math.round(BRIEF.length * sg(.2, 1.3)));
    aibar.style.width = (out ? 0 : sg(1.3, 2.6) * 100) + "%";
    aistat.textContent = k < 1.3 ? "Writing brief…" : k < 2.7 ? "AI generating 10 directions…" : k < 4.3 ? "10 directions ready" : "Senior pick made";
    aiT.forEach((el, i) => { const on = !out && k > 1.6 + i * .11; el.className = on ? (k > 4.3 ? (i === 6 ? "on pick" : "on dim") : "on") : ""; });
    const cp = sg(3.1, 4.2), ce = cp < .5 ? 4 * cp * cp * cp : 1 - Math.pow(-2 * cp + 2, 3) / 2;
    const tx = 205 + (6 % 5) * 52 + 18, ty = 18 + Math.floor(6 / 5) * 50 + 22;
    aicur.style.transform = `translate(${(120 + (tx - 120) * ce).toFixed(1)}px,${(190 + (ty - 190) * ce).toFixed(1)}px)`;
    aicur.style.opacity = !out && k > 2.9 && k < 6.8 ? 1 : 0;
    aiok.classList.toggle("on", !out && k > 4.8);
  }
  function bento(t) {
    const k = t % 6;
    markEls.forEach((el, i) => el.classList.toggle("sel", i === Math.floor(t / 1.2) % 8));
    { // web design frames: eased step every 1.6 s, computed per frame (no CSS transition lag)
      const st = t / 1.6, n = Math.floor(st), fr = st - n, e = fr < .5 ? 4 * fr * fr * fr : 1 - Math.pow(-2 * fr + 2, 3) / 2, step = n + Math.min(1, e * 1.25);
      frmEls.forEach((f, i) => { const s2 = ((i - step) % 3 + 3) % 3; const fade = s2 > 2 ? 1 - (s2 - 2) : (s2 < .4 ? s2 / .4 * .0 + 1 : 1);
        f.style.transform = `translate(${s2 * 48}px,${s2 * 14}px) scale(${1 - s2 * .06})`; f.style.zIndex = 10 - Math.round(s2 * 3); f.style.opacity = (Math.max(0, 1 - s2 * .25) * Math.min(1, fade)).toFixed(3); });
    }
    const n = Math.min(CODE.length, Math.floor(k * 1.6)); code.innerHTML = CODE.slice(0, n).join("<br>") + (k % 1 < .5 ? "▍" : ""); pub.style.opacity = n >= CODE.length ? 1 : 0;
    aiScene(t);
    const m = Math.max(2, Math.floor(Math.min(1, k / 3) * P.length)), pts = P.slice(0, m).map((y, i) => `${i * 23.6},${y}`).join(" ");
    ch.innerHTML = `<defs><linearGradient id="cg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#c8f03c"/><stop offset="1" stop-color="#c8f03c" stop-opacity="0"/></linearGradient></defs><polygon points="0,110 ${pts} ${(m - 1) * 23.6},110" fill="url(#cg)" opacity=".7"/><polyline points="${pts}" fill="none" stroke="#0b0e13" stroke-width="2" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>`;
    rev.textContent = "€" + Math.round(48210 * Math.min(1, .4 + k / 5)).toLocaleString("en");
  }

  return bento;
  })() : null;

  /* persona tabs (auto-advance until the user clicks): each persona re-tints the glass,
     with a refraction surge on change, a sliding glass indicator and an autoplay progress bar */
  const tabs = $$(".ptab"), panes = $$(".ppane"); let tabI = 0, tabAuto = true, tabT = 0;
  const pers = $(".persona"), pgl = pers && $(".pgbg", pers), ptabs = pers && $(".ptabs", pers);
  const pals = pers && pers.dataset.pals ? pers.dataset.pals.split("|") : [];
  const moveInd = () => { const b = tabs[tabI]; if (!b || !ptabs) return; ptabs.style.setProperty("--ix", b.offsetLeft + "px"); ptabs.style.setProperty("--iw", b.offsetWidth + "px"); };
  const setTab = i => {
    const changed = i !== tabI; tabI = i;
    tabs.forEach((b, j) => { b.classList.toggle("on", j === i); b.setAttribute("aria-selected", j === i); });
    panes.forEach((p, j) => p.classList.toggle("on", j === i));
    document.querySelectorAll(".pvset").forEach((v, j) => v.classList.toggle("on", j === i));
    moveInd();
    if (ptabs) { ptabs.classList.remove("run"); void ptabs.offsetWidth; if (tabAuto) ptabs.classList.add("run"); }
    if (pgl && pgl.glass && pals[i]) { pgl.glass.setPal(pals[i]); if (changed) pgl.glass.kick(); }
    if (pers) pers.dataset.p = i;
  };
  tabs.forEach((b, i) => b.addEventListener("click", () => { tabAuto = false; setTab(i); }));
  if (pers) {
    setTab(0); addEventListener("resize", moveInd);
  }

  /* CTA: glass chips drift in parallax with the pointer (background and button stay fixed) */
  $$(".cta-glass").forEach(sec => {
    if (!matchMedia("(hover:hover)").matches) return;
    sec.addEventListener("pointermove", ev => { const r = sec.getBoundingClientRect(); sec.style.setProperty("--mx", ((ev.clientX - r.left) / r.width * 2 - 1).toFixed(3)); sec.style.setProperty("--my", ((ev.clientY - r.top) / r.height * 2 - 1).toFixed(3)); });
    sec.addEventListener("pointerleave", () => { sec.style.setProperty("--mx", 0); sec.style.setProperty("--my", 0); });
  });

  /* reveal + counters */
  const rv = $$("[data-rv]");
  if ("IntersectionObserver" in window && !reduce && isNaN(FIX)) {
    const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); count(en.target); } }), { threshold: .15 });
    rv.forEach(el => io.observe(el));
  } else rv.forEach(el => el.classList.add("in"));
  function count(el) {
    const b = el.querySelector("[data-count]"); if (!b) return;
    const to = +b.dataset.count, suf = b.dataset.suffix || "", t0 = performance.now();
    (function f(n) { const k = clamp((n - t0) / 1200); b.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))) + suf; if (k < 1) requestAnimationFrame(f); })(t0);
  }


  const PROB = $("#grows") ? (() => {
  /* ===== The problem — card scenes ===== */
  const scs = $$(".sc");
  const fitScenes = () => scs.forEach(sc => {
    const vw = sc.parentElement.clientWidth, dw = +sc.dataset.w;
    sc.style.width = dw + "px"; sc.style.height = sc.dataset.h + "px";
    if (sc.parentElement.classList.contains("vizai")) {
      const vh = sc.parentElement.clientHeight, dh = +sc.dataset.h, k = Math.min(1.05, (vw - 24) / dw, (vh - 12) / dh);
      sc.style.left = ((vw - dw * k) / 2).toFixed(1) + "px"; sc.style.top = ((vh - dh * k) / 2).toFixed(1) + "px";
      sc.style.transform = `scale(${k.toFixed(3)})`; return;
    }
    sc.style.transform = `scale(${Math.max(.62, Math.min(1.25, vw / dw)).toFixed(3)})`;
  });
  fitScenes(); addEventListener("resize", fitScenes);
  const GR = [["Brief", 0, 1.5], ["Account mgr", 1, 2], ["Strategy", 2.5, 2.5], ["Design", 4.5, 3], ["Dev", 7, 3.2], ["QA", 9.5, 1.3], ["Revisions", 10.2, 1.8, "rev"]];
  const grows = $("#grows");
  grows.innerHTML = GR.map(r => `<div class="grow"><span>${r[0]}</span><div class="gtrack"><i class="${r[3] || ""}"></i></div></div>`).join("");
  const gbars = $$("#grows i");
  const sbi = $("#sbi"), sok = $("#sok"), pscr = $("#pscr"), toast = $("#toast");
  const ROLES = [["AM", "Account manager", "Kickoff"], ["ST", "Strategist", "Brief v2"], ["DS", "Designer", "Hand-off"], ["DV", "Developer", "Hand-off"], ["QA", "QA", "Back to design"]];
  $("#troles").innerHTML = ROLES.map(r => `<div class="trow"><span class="av">${r[0]}</span><div><b>${r[1]}</b><small>Agency team</small></div><em>${r[2]}</em></div>`).join("");
  const trows = $$("#troles .trow"), tnew = $("#tnew"), hba = $("#hba"), hna = $("#hna"), hbn = $("#hbn");
  const isoT = $$("#iso i"), isob = $("#isob"), pcN = $("#pcN");
  const mevs = $$("#mstack .mev"), mship = $("#mship"), pdN = $("#pdN");
  const shards = $("#shards"), peN = $("#peN");
  const seg = (t, a, b) => clamp((t - a) / (b - a));
  function problem(t) {
    // A
    let k = t % 10, out = k > 9.4;
    gbars.forEach((b, i) => { const r = GR[i], p = out ? 0 : seg(k, .3 + i * .75, 1.05 + i * .75); b.style.left = r[1] / 12 * 100 + "%"; b.style.width = r[2] / 12 * 100 * p + "%"; b.classList.toggle("lead", p > 0 && p < 1); });
    sbi.style.width = (out ? 0 : seg(k, .8, 3) * 100) + "%"; sok.classList.toggle("on", !out && k > 3.1);
    pscr.classList.toggle("on", !out && k > 1.8); toast.classList.toggle("on", !out && k > 3.2);
    // B
    k = t % 10; out = k > 9.5;
    trows.forEach((r, i) => { const vis = !out && k > .2 + i * .3; r.style.opacity = vis ? "" : 0; r.style.transform = vis ? "" : "translateY(8px)"; r.classList.toggle("off", !out && k > 4 + i * .12); });
    tnew.classList.toggle("on", !out && k > 4.8);
    const h = out ? 0 : Math.round(6 * seg(k, .5, 3.5)); hna.textContent = h; hba.style.width = h / 6 * 100 + "%"; hbn.style.width = (out ? 0 : 3 * seg(k, 4.8, 5.3)) + "%";
    // C — isometric explorations: tiles light up, one is lifted and picked
    k = t % 8; out = k > 7.5;
    const g = out ? 0 : Math.min(12, Math.floor(seg(k, .3, 2.6) * 12.99));
    isoT.forEach((el, i) => { el.className = out ? "" : (k > 3.4 ? (i === 6 ? "pick" : "dim") : (i < g ? "gen" : "")); });
    isob.classList.toggle("on", !out && k > 3.9);
    if (pcN) pcN.textContent = (out ? 0 : Math.round(10 * seg(k, .3, 2.6))) + "×";
    // D — status calls appear, then dissolve; the release ships
    k = t % 8; out = k > 7.5;
    mevs.forEach((el, i) => { el.classList.toggle("in", !out && k > .2 + i * .35); el.classList.toggle("gone", !out && k > 2.4 + i * .45); });
    mship.classList.toggle("on", !out && k > 4.1);
    if (pdN) pdN.textContent = out || k < 2.4 ? 3 : Math.max(0, 3 - mevs.filter((_, i) => k > 2.4 + i * .45).length);
    // E — hand-offs shatter the idea; one team keeps it whole
    k = t % 8; out = k > 7.5;
    shards.classList.toggle("split", !out && k > .6 && k < 6.8);
    if (peN) peN.textContent = (out ? 0 : Math.round(100 * seg(k, .4, 2.8))) + "%";
  }
  return problem;
  })() : null;

  /* work: cover flow */
  (() => {
    const cf = $("#cflow"); if (!cf) return;
    const fr = $$(".cfr", cf), dots = $$(".cfdot"), n = fr.length, info = $(".cfinfo");
    const cft = $("#cft"), cfn = $("#cfn"), cfc = $("#cfc"), cfl = $("#cfl");
    let a = 0, timer = 0, vis = false, hover = false;
    const L = [[0, 0, 1, 1], [.66, 38, .8, .6], [1.02, 48, .66, .35]];
    function place() {
      fr.forEach((f, i) => {
        let d = i - a; if (d > n / 2) d -= n; if (d < -n / 2) d += n;
        const ad = Math.abs(d), s = Math.sign(d), l = L[Math.min(ad, 2)];
        f.style.transform = `translateX(calc(var(--fw) * ${s * l[0]})) rotateY(${-s * l[1]}deg) scale(${l[2]})`;
        f.style.filter = ad ? `brightness(${l[3]})` : ""; f.style.opacity = ad > 2 ? 0 : 1;
        f.style.zIndex = 10 - ad; f.style.pointerEvents = ad > 2 ? "none" : "";
        f.classList.toggle("c", !ad); f.tabIndex = ad ? -1 : 0; f.setAttribute("aria-hidden", ad ? "true" : "false");
      });
      dots.forEach((d, i) => d.classList.toggle("on", i === a));
      const f = fr[a]; info.classList.add("sw");
      setTimeout(() => { cft.textContent = f.dataset.tag; cfn.textContent = f.dataset.name; cfc.textContent = f.dataset.card; cfl.href = f.getAttribute("href"); info.classList.remove("sw"); }, 200);
    }
    const go = i => { a = (i + n) % n; place(); };
    const auto = () => { clearInterval(timer); if (!reduce && vis && !hover) timer = setInterval(() => go(a + 1), 5000); };
    fr.forEach((f, i) => f.addEventListener("click", ev => { if (i !== a) { ev.preventDefault(); go(i); auto(); } }));
    dots.forEach((d, i) => d.addEventListener("click", () => { go(i); auto(); }));
    $(".cfarr.prev").addEventListener("click", () => { go(a - 1); auto(); });
    $(".cfarr.next").addEventListener("click", () => { go(a + 1); auto(); });
    let x0 = null, moved = false;
    cf.addEventListener("pointerdown", ev => { x0 = ev.clientX; moved = false; });
    cf.addEventListener("pointerup", ev => { if (x0 === null) return; const dx = ev.clientX - x0; x0 = null; if (Math.abs(dx) > 40) { moved = true; go(a + (dx < 0 ? 1 : -1)); auto(); } });
    cf.addEventListener("click", ev => { if (moved) { ev.preventDefault(); moved = false; } }, true);
    cf.addEventListener("keydown", ev => { if (ev.key === "ArrowRight") { go(a + 1); auto(); } if (ev.key === "ArrowLeft") { go(a - 1); auto(); } });
    cf.addEventListener("mouseenter", () => { hover = true; auto(); }); cf.addEventListener("mouseleave", () => { hover = false; auto(); });
    if ("IntersectionObserver" in window) new IntersectionObserver(([en]) => { vis = en.isIntersecting; auto(); }).observe(cf); else { vis = true; auto(); }
    document.addEventListener("visibilitychange", () => { vis = !document.hidden && vis; auto(); });
    place();
  })();

  /* modal */
  const pm = $("#pmodal");
  if (pm) {
  $$(".pplus").forEach(b => b.addEventListener("click", () => {
    const c = b.closest(".pcard"); $("#pme").textContent = c.dataset.eb; $("#pmt").textContent = c.querySelector("h3").textContent; $("#pmp").textContent = c.dataset.body;
    pm.hidden = false; requestAnimationFrame(() => pm.classList.add("on"));
  }));
  const closeM = () => { pm.classList.remove("on"); setTimeout(() => (pm.hidden = true), 250); };
  $("#pmx").addEventListener("click", closeM); pm.addEventListener("click", e => { if (e.target === pm) closeM(); });
  addEventListener("keydown", e => { if (e.key === "Escape" && !pm.hidden) closeM(); });
  }


  /* project filters */
  $$(".fchip").forEach(b => b.addEventListener("click", () => {
    $$(".fchip").forEach(x => x.classList.toggle("on", x === b));
    const f = b.dataset.f;
    $$("#pjgrid .pjcard").forEach(c => c.classList.toggle("hide", !!f && !c.dataset.cat.includes(f)));
  }));

  /* contact form: endpoint if configured, otherwise opens the email app — with a visible fallback,
     because mailto does nothing on machines without a mail client (webmail, locked-down laptops) */
  const SVC = { "brand-identity": "Brand & Identity", "web-design": "Web Design", "webflow-development": "Webflow Development", "saas-products": "SaaS Products", "apple-apps": "Apple Platform Apps" };
  const ERR = { name: "Add your name so we know who to reply to.", email: "Add a valid email address so we can reply.", message: "Tell us a little about the project.", role: "Add your role.", consent: "Tick the box so we can publish your review." };
  $$("[data-cform]").forEach(form => {
    const st = form.querySelector(".fstat");
    try { const pre = SVC[new URLSearchParams(location.search).get("s")]; if (pre) { const box = form.querySelector(`input[name="services"][value="${pre}"]`); if (box) box.checked = true; } } catch (e) {}
    const check = f => {
      const bad = (f.type === "checkbox" ? !f.checked : !f.value.trim()) || (f.type === "email" && !/^\S+@\S+\.\S+$/.test(f.value));
      const wrap = f.closest(".fld") || f.closest(".ck2"); if (!wrap) return !bad;
      wrap.classList.toggle("err", bad);
      let m = wrap.querySelector(".ferr");
      if (bad) {
        if (!m) { m = document.createElement("small"); m.className = "ferr"; m.id = "e-" + (f.name || Math.random().toString(36).slice(2)); wrap.appendChild(m); }
        m.textContent = ERR[f.name] || "This field is required."; f.setAttribute("aria-invalid", "true"); f.setAttribute("aria-describedby", m.id);
      } else if (m) { m.remove(); f.removeAttribute("aria-invalid"); f.removeAttribute("aria-describedby"); }
      return !bad;
    };
    form.querySelectorAll("[required]").forEach(f => f.addEventListener("blur", () => { if (f.value || f.type === "checkbox") check(f); }));
    form.addEventListener("submit", async ev => {
      ev.preventDefault();
      let ok = true, first = null;
      form.querySelectorAll("[required]").forEach(f => { if (!check(f)) { ok = false; first = first || f; } });
      if (!ok) { st.textContent = "A few fields need attention."; first && first.focus(); return; }
      if (form._gotcha && form._gotcha.value) return;
      const d = new FormData(form), svc = d.getAll("services").join(", "), ep = form.dataset.endpoint;
      if (ep) {
        st.textContent = "Sending…";
        try { const r = await fetch(ep, { method: "POST", body: d, headers: { Accept: "application/json" } }); if (!r.ok) throw 0; form.reset(); st.textContent = "Thanks, we’ll reply within one business day."; }
        catch (e) { st.textContent = "Something went wrong. Email us at " + form.dataset.email; }
        return;
      }
      const rev = form.dataset.kind === "review";
      const subj = (rev ? "Review — " : "New project — ") + d.get("name");
      const body = rev ? `Name: ${d.get("name")}\nEmail: ${d.get("email")}\nRole: ${d.get("role") || "-"}\nCompany: ${d.get("company") || "-"}\nPermission to publish: yes\n\n${d.get("message")}`
        : `Name: ${d.get("name")}\nEmail: ${d.get("email")}\nCompany: ${d.get("company") || "-"}\nServices: ${svc || "-"}\nBudget: ${d.get("budget") || "-"}\n\n${d.get("message")}`;
      location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent(subj)}&body=${encodeURIComponent(body)}`;
      st.textContent = "Your email app should open with the message ready to send.";
      let fb = form.querySelector(".ffb");
      if (!fb) {
        fb = document.createElement("div"); fb.className = "ffb";
        fb.innerHTML = `<p><b>Nothing opened?</b> Send it to <a href="mailto:${form.dataset.email}">${form.dataset.email}</a>. Your message is copied below.</p><div class="ffb-row"><button type="button" class="btn ghost ffb-a">Copy address</button><button type="button" class="btn ghost ffb-m">Copy message</button></div>`;
        form.appendChild(fb);
      }
      const cp = (txt, b) => { (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(() => { b.textContent = "Copied"; }).catch(() => { b.textContent = "Select and copy manually"; }); };
      fb.querySelector(".ffb-a").onclick = e => cp(form.dataset.email, e.currentTarget);
      fb.querySelector(".ffb-m").onclick = e => cp(subj + "\n\n" + body, e.currentTarget);
    });
  });

  /* article table of contents */
  const tocA = $$(".toc a");
  if (tocA.length && "IntersectionObserver" in window) {
    const hs = tocA.map(a => document.getElementById(a.getAttribute("href").slice(1))).filter(Boolean);
    const io2 = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) tocA.forEach(a => a.classList.toggle("on", a.getAttribute("href") === "#" + en.target.id)); }), { rootMargin: "0px 0px -70% 0px" });
    hs.forEach(h => io2.observe(h));
  }

  /* loop */
  let lastT = 0;
  /* only animate what is on screen */
  const seen = { hero: true, bento: false, prob: false };
  if ("IntersectionObserver" in window) {
    const watch = (sel, key) => { const el = $(sel); if (!el) return; new IntersectionObserver(([en]) => { seen[key] = en.isIntersecting; }, { rootMargin: "100px" }).observe(el); };
    watch(".hero .stage", "hero"); watch(".bento", "bento"); watch(".pgrid", "prob");
  } else { seen.bento = seen.prob = true; }
  let fN = 0;
  function frame(t, force) {
    lastT = t; fN++;
    if (force || fN % 2 === 0) grads.forEach(g => { if (g.vis) grad(g, t); });   // gradients at ~30 fps
    if (GLASS && (force || fN % 2 === 0)) GLASS(t, force);                        // hero glass at ~30 fps
    if (HERO && (force || seen.hero)) HERO(t);
    if (BENTO && (force || seen.bento)) BENTO(t);
    if (PROB && (force || seen.prob)) PROB(t);
    if (tabs.length && tabAuto && t - tabT > 5) { tabT = t; setTab((tabI + 1) % tabs.length); }
  }
  addEventListener("resize", () => { grads.forEach(sizeG); grads.forEach(g => grad(g, lastT)); if (GLASS) GLASS(lastT, true); });
  if (!isNaN(FIX)) { $$(".row").forEach(r => (r.style.animation = "none")); tabAuto = false; frame(FIX, true); }
  else if (reduce) frame(5.8, true);
  else { const t0 = performance.now(); (function L(n) { requestAnimationFrame(L); if (document.hidden) return; try { frame(Math.max(0, (n - t0) / 1000)); } catch (err) { console.error(err); } })(t0); }
})();
