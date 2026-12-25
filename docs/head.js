// Lišta, přepínač jazyka, lišta framů a vrstevnice na pozadí.
(function () {
  var root = document.documentElement;
  root.classList.add("js");

  // Výška lišty do --head-h, aby pod ni šla lišta framů a kotvy; tmavé pozadí po odrolování.
  var nav = document.querySelector(".nav");
  if (nav) {
    var setHeight = function () { root.style.setProperty("--head-h", nav.offsetHeight + "px"); };
    setHeight();
    if (window.ResizeObserver) new ResizeObserver(setHeight).observe(nav);
    var onScroll = function () { nav.classList.toggle("scrolled", window.scrollY > 40); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    // Na úzkém okně se menu otevírá tlačítkem. Zavře ho druhé klepnutí, Esc, klepnutí mimo nebo odchod fokusu.
    var tl = nav.querySelector(".menu-tlacitko");
    var menu = function (otevrit) { nav.classList.toggle("menu-otevrene", otevrit); tl.setAttribute("aria-expanded", String(otevrit)); };
    tl.addEventListener("click", function () { menu(tl.getAttribute("aria-expanded") !== "true"); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && tl.getAttribute("aria-expanded") === "true") { menu(false); tl.focus(); }
    });
    document.addEventListener("click", function (e) {
      if (tl.getAttribute("aria-expanded") !== "true" || nav.contains(e.target)) return;
      e.preventDefault(); e.stopPropagation(); menu(false); // klepnutí mimo jen zavře menu, neotevře obrázek pod prstem
    }, true);
    nav.addEventListener("focusout", function (e) { if (e.relatedTarget && !nav.contains(e.relatedTarget)) menu(false); });
  }

  // Přepnutí jazyka zůstane u stejného oddílu (kotvy jsou v obou jazycích stejné).
  var lang = document.querySelector("[data-jazyk]");
  if (lang) lang.addEventListener("click", function () { lang.href = lang.href.split("#")[0] + location.hash; });

  // Lišta framů ukazuje, u kterého framu čtenář je.
  var links = document.querySelectorAll(".frame-nav a");
  if (links.length && window.IntersectionObserver) {
    var byId = {};
    links.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        links.forEach(function (a) { a.removeAttribute("aria-current"); });
        var a = byId[e.target.id], ol = a.closest("ol");
        a.setAttribute("aria-current", "true");
        ol.scrollLeft = a.offsetLeft - ol.offsetLeft - ol.clientWidth / 2;
      });
    }, { rootMargin: "-35% 0px -60% 0px" });
    document.querySelectorAll(".frame").forEach(function (f) { io.observe(f); });
  }

  // Pole: vrstevnice jako na mapě, které se zvolna přelévají, aby nerušily při čtení. Pod textem jsou skoro neviditelné.
  // Nejvýš 30 snímků za sekundu, kreslí se jen to, co je vidět. Bez WebGL zůstane přechod.
  // Pohyb se řídí systémovým „Omezit pohyb“; tlačítko v úvodu ho přepne a volba se pamatuje.
  var KLIC = "studie-pohyb", volba = null;
  try { volba = localStorage.getItem(KLIC); } catch (e) { /* bez úložiště platí nastavení systému */ }
  var hraje = volba ? volba === "1" : !matchMedia("(prefers-reduced-motion: reduce)").matches;
  var pole = [];
  var FS = "precision highp float;uniform vec2 r;uniform float t,px,sila;uniform vec3 m,cA,cB,cC;" +
    "float h(vec2 p){return fract(sin(dot(mod(p,997.),vec2(127.1,311.7)))*43758.5453);}" +
    "float vyska(vec2 p,float c){vec2 q=p+.28*vec2(sin(p.y*1.7+c),cos(p.x*1.5-c*.8));" +
    "return .5*sin(q.x*2.3+c*.6)+.42*sin(q.y*2.9-c*.5+q.x*1.1)+.22*sin(q.x*4.1-q.y*3.3+c*.7);}" +
    "void main(){vec2 g=gl_FragCoord.xy,uv=g/r;float S=620.*px,c=(t+60.)*.05,e=1.5*px/S,n=9.;" +
    "vec2 p=(g-r)/S+vec2(2.4,2.965),d=(g-m.xy*r)/S;p-=d*m.z*.12*exp(-dot(d,d)*8.);" +
    "float f=vyska(p,c);vec2 sklon=vec2(vyska(p+vec2(e,0.),c)-f,vyska(p+vec2(0.,e),c)-f)/1.5;" +
    "float vzd=abs(fract(f*n)-.5)/max(length(sklon)*n,.004);" +
    "float cara=(1.-smoothstep(.3,1.2,vzd))*(.42+.5*step(mod(floor(f*n),4.),.5));" + // každá čtvrtá je výraznější
    "float kraj=mix(.1,1.,smoothstep(.42,.86,uv.x))*mix(.42,1.,smoothstep(500.,1000.,r.x/px));" +
    "kraj*=mix(1.,.22,smoothstep(640.,900.,(r.y-g.y)/px));" + // v úvodu je dole pod obrázky další text
    "vec3 col=mix(cA,cB,clamp((.5+f*.55)*kraj,0.,1.));" +
    "col=mix(col,cC,clamp(cara*sila*kraj,0.,1.));" +
    "col+=(h(g)-.5)*.018;" +
    "gl_FragColor=vec4(col,1.);}";
  var hex = function (x) { return [1, 3, 5].map(function (i) { return parseInt(x.slice(i, i + 2), 16) / 255; }); };
  document.querySelectorAll("canvas[data-pole]").forEach(function (c, poradi) {
    var col = c.dataset.pole.split(" ");
    var gl = c.getContext("webgl", { antialias: false });
    if (!gl) {
      c.style.background = "radial-gradient(60% 60% at 80% 45%, " + col[2] + "55, transparent 70%), " + col[0];
      return;
    }
    var sh = function (type, src) { var x = gl.createShader(type); gl.shaderSource(x, src); gl.compileShader(x); return x; };
    var pr = gl.createProgram();
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, "attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}"));
    gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS));
    gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error("Pole: shader se nesestavil. " + gl.getProgramInfoLog(pr));
    gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    var loc = gl.getAttribLocation(pr, "p"); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    var U = function (n) { return gl.getUniformLocation(pr, n); };
    gl.uniform3fv(U("cA"), hex(col[0])); gl.uniform3fv(U("cB"), hex(col[1])); gl.uniform3fv(U("cC"), hex(col[2]));
    gl.uniform1f(U("sila"), +c.dataset.sila);
    var ur = U("r"), ut = U("t"), um = U("m"), up = U("px");
    var tx = .5, ty = .5, tz = 0, mx = .5, my = .5, mz = 0, visible = false, running = false, last = 0;
    var cas = 8 + poradi * 11, hustota = 1; // každé pole začíná v jiné fázi
    var draw = function () {
      mx += (tx - mx) * .08; my += (ty - my) * .08; mz += (tz - mz) * .06;
      gl.uniform2f(ur, c.width, c.height); gl.uniform1f(up, hustota); gl.uniform1f(ut, cas); gl.uniform3f(um, mx, my, mz);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
    var size = function () {
      hustota = Math.min(window.devicePixelRatio || 1, 1.5); // jemné linky potřebují plné rozlišení
      c.width = Math.max(1, Math.round(c.clientWidth * hustota)); c.height = Math.max(1, Math.round(c.clientHeight * hustota));
      gl.viewport(0, 0, c.width, c.height); draw();
    };
    var loop = function (now) {
      if (!visible || document.hidden || !hraje) { running = false; return; }
      if (now - last > 32) { cas += Math.min(now - last, 100) / 1000; last = now; draw(); }
      requestAnimationFrame(loop);
    };
    var start = function () { if (!running && hraje && visible) { running = true; last = performance.now(); requestAnimationFrame(loop); } };
    if (window.ResizeObserver) new ResizeObserver(size).observe(c); else window.addEventListener("resize", size);
    size();
    var host = c.parentElement;
    host.addEventListener("pointermove", function (e) { var b = c.getBoundingClientRect(); tx = (e.clientX - b.left) / b.width; ty = 1 - (e.clientY - b.top) / b.height; tz = 1; });
    host.addEventListener("pointerleave", function () { tz = 0; });
    if (window.IntersectionObserver) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; start(); }).observe(c);
    else { visible = true; start(); }
    document.addEventListener("visibilitychange", start);
    pole.push(start);
  });

  var hero = document.querySelector(".hero");
  if (hero && pole.length) {
    var cs = root.lang === "cs", b = document.createElement("button");
    b.type = "button"; b.className = "pohyb";
    var popis = function () {
      b.textContent = hraje ? (cs ? "Zastavit pohyb" : "Stop motion") : (cs ? "Spustit pohyb" : "Play motion");
      b.dataset.hraje = hraje ? "1" : "0";
    };
    b.addEventListener("click", function () {
      hraje = !hraje; popis();
      try { localStorage.setItem(KLIC, hraje ? "1" : "0"); } catch (e) { /* volba platí jen pro tuto stránku */ }
      pole.forEach(function (start) { start(); });
    });
    popis(); hero.appendChild(b);
  }
})();
