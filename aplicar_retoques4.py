"""Cuarta ronda: espejo portal real, mensaje de los papas y favicon de manzana."""

ruta = "zoe_plantilla.html"
t = open(ruta, encoding="utf8").read()
bo = open("boceto_espejo.html", encoding="utf8").read()
sombreadores = bo[bo.index("var vs="):bo.index("function sh(")]


def cambiar(viejo, nuevo):
    global t
    n = t.count(viejo)
    if n != 1:
        raise SystemExit(f"No coincide ({n}): {viejo[:70]!r}")
    t = t.replace(viejo, nuevo)


def cortar(inicio, fin, nuevo=""):
    global t
    a = t.index(inicio)
    b = t.index(fin, a)
    t = t[:a] + nuevo + t[b:]


# --- Favicon
cambiar('<title>Baby Shower de Zoe Adhara</title>', '''<title>Baby Shower de Zoe Adhara</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" type="image/png" sizes="192x192" href="favicon.png">
<link rel="apple-touch-icon" href="favicon.png">
<meta name="theme-color" content="#420001">''')

# --- Mensaje de los papas
cortar('<div class="adorno" data-b aria-hidden="true"><i></i></div>\n      <p class="relato" data-b>', '    </div>\n  </section>\n\n  <section class="capitulo oscuro" data-velo="66', '''<div class="adorno" data-b aria-hidden="true"><i></i></div>
      <h2 class="titular" data-b>Nuestra princesa</h2>
      <p class="relato" data-b>Estamos muy felices y nos sentimos muy afortunados de que hayas llegado a nuestra vida. Eres una bendición, y nosotros nos encargaremos de cuidarte y de hacer que todos tus días sean felices.</p>
      <p class="relato" data-b>Contamos los días para que llegues a nuestras vidas a llenarnos de felicidad con tu presencia. Eres lo más bonito que la vida nos ha dado.</p>
      <p class="firma-papas" data-b>Papá y mamá</p>
      <div class="adorno" data-b aria-hidden="true"><i></i></div>
''')
cambiar('.relato em{font-style:italic;font-weight:600;color:var(--rosa)}', '.firma-papas{font-family:var(--cuento);font-style:italic;font-size:clamp(24px,3.6vw,30px);line-height:1.1;color:var(--rosa)}')

# --- Espejo portal: estilos
cortar('/* El espejo magico */', '/* Detalles */', '''/* El espejo portal */
.espejo{position:relative;width:min(100%,430px);aspect-ratio:400/530}
.halo-espejo{position:absolute;left:8%;right:8%;top:6%;bottom:6%;border-radius:50%;animation:halo 4s ease-in-out infinite}
@keyframes halo{0%,100%{box-shadow:0 0 40px 10px rgba(120,190,245,.38)}50%{box-shadow:0 0 72px 22px rgba(249,190,214,.42)}}
.agua-espejo{position:absolute;left:11%;right:11%;top:9%;bottom:9%;border-radius:50%;overflow:hidden;cursor:pointer;touch-action:pan-y;background:radial-gradient(ellipse at 50% 50%,#fff 0,#cfeafc 34%,#4f96cf 66%,#06223f 100%)}
.agua-espejo canvas{width:100%;height:100%;display:block}
.agua-espejo::after{content:"";position:absolute;inset:0;border-radius:50%;box-shadow:inset 0 0 42px 12px rgba(2,18,38,.85),inset 0 0 9px 3px rgba(0,0,0,.75);pointer-events:none}
.marco-espejo{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.cristal{position:absolute;left:11%;right:11%;top:9%;bottom:9%;display:grid;place-items:center;align-content:center;gap:2px;pointer-events:none;color:#2e0003;animation:flota 5s ease-in-out infinite;filter:url(#agua)}
.cristal::before{content:"";position:absolute;left:8%;right:8%;top:20%;bottom:20%;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.82),rgba(255,255,255,.5) 62%,rgba(255,255,255,0))}
.cristal>*{position:relative}
@keyframes flota{50%{transform:translateY(-6px)}}
.dias{display:grid;justify-items:center;line-height:1}
.dias .cifras{font-size:clamp(78px,24vw,108px)}
.dias small{font-family:var(--texto);font-size:clamp(11px,3vw,13px);font-weight:700;letter-spacing:.2em;text-transform:uppercase;margin-top:2px;text-shadow:0 0 8px #fff,0 0 3px #fff}
.resto{display:flex;align-items:flex-start;justify-content:center;gap:clamp(9px,3vw,16px);margin-top:8px}
.unidad{display:grid;justify-items:center;line-height:1;min-width:0}
.unidad .cifras{font-size:clamp(32px,10vw,44px)}
.unidad small{font-family:var(--texto);font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin-top:3px;text-shadow:0 0 8px #fff,0 0 3px #fff}
.cifras{display:inline-flex;font-family:var(--cuento);font-weight:400;font-variant-numeric:lining-nums tabular-nums;color:#2e0003}
.casilla{position:relative;display:block;width:.62em;height:1.12em;overflow:hidden}
.casilla span{position:absolute;inset:0;text-align:center;line-height:1.12;text-shadow:0 0 10px #fff}
.casilla .sale{animation:sale .55s var(--ease) both}
.casilla .entra{animation:entra .55s var(--ease) both}
@keyframes sale{to{transform:translateY(100%);opacity:0}}
@keyframes entra{from{transform:translateY(-100%);opacity:0}}
.gran-dia{display:none;font-family:var(--cuento);font-style:italic;font-size:clamp(34px,9vw,48px);line-height:1.08;text-align:center;color:#2e0003;text-shadow:0 0 12px #fff}
.espejo.fin .dias,.espejo.fin .resto{display:none}
.espejo.fin .gran-dia{display:block}

''')
# La portada usa la misma unidad de contador solo si se vuelve a poner; ya no hace falta su color
cambiar('  --rosas-base:url(__ROSAS_BASE__);\n', '')

# --- Espejo portal: estructura
cortar('<section class="capitulo oscuro" data-velo="66,0,1,.9,.55">', '<div class="respiro"', '''<section class="capitulo oscuro" aria-label="Cuenta regresiva" data-velo="66,0,1,.9,.55">
    <div class="dentro">
      <div class="espejo" id="espejo" data-b>
        <div class="halo-espejo" aria-hidden="true"></div>
        <div class="agua-espejo" id="aguaEspejo"><canvas id="aguaLienzo" aria-hidden="true"></canvas></div>
        <div class="cristal" role="timer" id="cristal">
          <div class="dias"><span class="cifras" id="dias" aria-hidden="true"></span><small id="dias-t">días</small></div>
          <div class="resto" aria-hidden="true">
            <div class="unidad"><span class="cifras" id="horas"></span><small id="horas-t">horas</small></div>
            <div class="unidad"><span class="cifras" id="minutos"></span><small id="minutos-t">min</small></div>
            <div class="unidad"><span class="cifras" id="segundos"></span><small id="segundos-t">seg</small></div>
          </div>
          <p class="gran-dia">¡Hoy es el gran día!</p>
        </div>
        <svg class="marco-espejo" viewBox="0 0 400 530" aria-hidden="true">
          <defs>
            <filter id="agua" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence id="ondaLetra" type="fractalNoise" baseFrequency=".011 .019" numOctaves="1" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3" xChannelSelector="R" yChannelSelector="G"/></filter>
            <filter id="metal" x="-8%" y="-8%" width="116%" height="116%" color-interpolation-filters="sRGB">
              <feGaussianBlur in="SourceAlpha" stdDeviation="2.3" result="a"/>
              <feSpecularLighting in="a" surfaceScale="6" specularConstant="1.25" specularExponent="26" lighting-color="#ffffff" result="s"><fePointLight x="110" y="-90" z="240"/></feSpecularLighting>
              <feComposite in="s" in2="SourceAlpha" operator="in" result="s2"/>
              <feDiffuseLighting in="a" surfaceScale="5" diffuseConstant="1.05" lighting-color="#dfe8f0" result="d"><feDistantLight azimuth="235" elevation="52"/></feDiffuseLighting>
              <feComposite in="d" in2="SourceAlpha" operator="in" result="d2"/>
              <feMerge><feMergeNode in="d2"/><feMergeNode in="s2"/></feMerge>
            </filter>
            <radialGradient id="perla" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#f4eef0"/><stop offset="1" stop-color="#a99aa2"/></radialGradient>
          </defs>
          <g filter="url(#metal)" fill="#fff" stroke="#fff">
            <ellipse cx="200" cy="265" rx="168" ry="229" fill="none" stroke-width="6"/>
            <ellipse cx="200" cy="265" rx="181" ry="242" fill="none" stroke-width="15"/>
            <ellipse cx="200" cy="265" rx="193" ry="254" fill="none" stroke-width="3"/>
            <g id="adornosMarco" stroke-width="0"></g>
            <g stroke-width="0">
              <path d="M200-14c7 15 18 23 33 25-9 6-12 14-11 24 12-9 28-8 42 3-17 2-30 11-37 25-10-9-19-14-27-14s-17 5-27 14c-7-14-20-23-37-25 14-11 30-12 42-3 1-10-2-18-11-24 15-2 26-10 33-25Z"/>
              <path d="M200 544c7-15 18-23 33-25-9-6-12-14-11-24 12 9 28 8 42-3-17-2-30-11-37-25-10 9-19 14-27 14s-17-5-27-14c-7 14-20 23-37 25 14 11 30 12 42 3 1 10-2 18-11 24 15 2 26 10 33 25Z"/>
              <path d="M4 265c11-8 17-19 18-32 6 9 13 12 22 12-9 10-9 30 0 40-9 0-16 3-22 12-1-13-7-24-18-32Z"/>
              <path d="M396 265c-11-8-17-19-18-32-6 9-13 12-22 12 9 10 9 30 0 40 9 0 16 3 22 12 1-13 7-24 18-32Z"/>
            </g>
          </g>
          <g id="perlasMarco"></g>
          <ellipse id="brilloMarco" cx="200" cy="265" rx="181" ry="242" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-dasharray="70 1400" opacity=".85"/>
          <circle cx="200" cy="34" r="9" fill="#5a0208" stroke="#fff" stroke-width="2"/><circle cx="197" cy="31" r="2.6" fill="#fff" opacity=".85"/>
          <circle cx="200" cy="496" r="9" fill="#5a0208" stroke="#fff" stroke-width="2"/><circle cx="197" cy="493" r="2.6" fill="#fff" opacity=".85"/>
        </svg>
      </div>
    </div>
  </section>

  ''')

# --- Espejo portal: comportamiento
cambiar("  /* ---------- Confirmacion ---------- */", """  /* ---------- Marco y agua del espejo ---------- */
  (function(){
    var m = '', p = '', i, a, N = 36;
    for(i = 0; i < N; i++){
      a = i / N * Math.PI * 2;
      var co = Math.cos(a), si = Math.sin(a);
      if(Math.abs(co) < .14 || Math.abs(si) < .09) continue;
      m += '<g transform="translate(' + (200 + co * 193).toFixed(1) + ' ' + (265 + si * 254).toFixed(1) + ') rotate(' + (a * 180 / Math.PI + 90).toFixed(1) + ')"><path d="M-14 4C-16-9-5-16 0-6C5-16 16-9 14 4C9-3 5-1 0 5C-5-1-9-3-14 4Z"/><circle cy="-11" r="2.3"/></g>';
    }
    $('adornosMarco').innerHTML = m;
    for(i = 0; i < 72; i++){
      a = i / 72 * Math.PI * 2;
      p += '<circle cx="' + (200 + Math.cos(a) * 172.5).toFixed(1) + '" cy="' + (265 + Math.sin(a) * 233.5).toFixed(1) + '" r="3.5" fill="url(#perla)"/>';
    }
    $('perlasMarco').innerHTML = p;

    var cv = $('aguaLienzo'), gl = null, iniciado = false, visible = false, corriendo = false;
    var uT, uA, uR, ondas = new Float32Array(40), idx = 0, t0 = 0, T = 8, AS = 1, prox = 0, ult = 0, cf = 0, giro = 0;
    function sh(tipo, src){ var o = gl.createShader(tipo); gl.shaderSource(o, src); gl.compileShader(o); return gl.getShaderParameter(o, gl.COMPILE_STATUS) ? o : null; }
    function medida(){
      if(!gl) return;
      var w = cv.clientWidth, h = cv.clientHeight, d = innerWidth < 700 ? 1 : Math.min(devicePixelRatio || 1, 1.5);
      if(!w) return;
      cv.width = Math.round(w * d); cv.height = Math.round(h * d);
      gl.viewport(0, 0, cv.width, cv.height);
      AS = h / w;
      pintar();
    }
    function pintar(){ if(!gl) return; gl.uniform1f(uT, T); gl.uniform1f(uA, AS); gl.uniform4fv(uR, ondas); gl.drawArrays(gl.TRIANGLES, 0, 3); }
    function iniciar(){
      iniciado = true;
      try { gl = cv.getContext('webgl', {antialias: false, alpha: false, powerPreference: 'low-power'}); } catch(e){ gl = null; }
      if(!gl){ cv.style.display = 'none'; return; }
      __SOMBREADORES__
      var fv = sh(gl.VERTEX_SHADER, vs), ff = sh(gl.FRAGMENT_SHADER, fs);
      if(!fv || !ff){ gl = null; cv.style.display = 'none'; return; }
      var pr = gl.createProgram(); gl.attachShader(pr, fv); gl.attachShader(pr, ff); gl.linkProgram(pr); gl.useProgram(pr);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      var la = gl.getAttribLocation(pr, 'a'); gl.enableVertexAttribArray(la); gl.vertexAttribPointer(la, 2, gl.FLOAT, false, 0, 0);
      uT = gl.getUniformLocation(pr, 'T'); uA = gl.getUniformLocation(pr, 'AS'); uR = gl.getUniformLocation(pr, 'R');
      cv.addEventListener('webglcontextlost', function(ev){ ev.preventDefault(); gl = null; cv.style.display = 'none'; });
      addEventListener('resize', medida);
      t0 = performance.now();
      medida();
      arrancar();
    }
    function onda(x, y, am){ ondas[idx * 4] = x; ondas[idx * 4 + 1] = y; ondas[idx * 4 + 2] = T; ondas[idx * 4 + 3] = am; idx = (idx + 1) % 10; }
    function pos(e){ var r = cv.getBoundingClientRect(); return [((e.clientX - r.left) / r.width - .5) * 2, -((e.clientY - r.top) / r.height - .5) * 2 * AS]; }
    function arrancar(){ if(quieto || corriendo || !gl || !visible) return; corriendo = true; requestAnimationFrame(cuadro); }
    function cuadro(now){
      if(!visible || document.hidden || !gl){ corriendo = false; return; }
      requestAnimationFrame(cuadro);
      T = (now - t0) / 1000;
      giro -= 4; $('brilloMarco').setAttribute('stroke-dashoffset', giro);
      if(T > prox){
        var an = Math.random() * 6.283, r = Math.sqrt(Math.random()) * .8;
        onda(Math.cos(an) * r, Math.sin(an) * r * AS, .05 + Math.random() * .05);
        prox = T + .9 + Math.random() * 1.3;
      }
      if(++cf % 3 === 0) $('ondaLetra').setAttribute('baseFrequency', (.011 + Math.sin(T * .7) * .0016).toFixed(4) + ' ' + (.019 + Math.cos(T * .5) * .0022).toFixed(4));
      pintar();
    }
    var agua = $('aguaEspejo');
    agua.addEventListener('pointerdown', function(e){ var q = pos(e); onda(q[0], q[1], .11); });
    agua.addEventListener('pointermove', function(e){ if(T - ult < .2) return; ult = T; var q = pos(e); onda(q[0], q[1], .045); });
    document.addEventListener('visibilitychange', arrancar);
    /* El agua solo se calcula mientras el espejo esta a la vista */
    if('IntersectionObserver' in window){
      new IntersectionObserver(function(es){
        visible = es[0].isIntersecting;
        if(visible && !iniciado) iniciar();
        arrancar();
      }, {rootMargin: '200px 0px'}).observe($('espejo'));
    } else { visible = true; iniciar(); }
  })();

  /* ---------- Confirmacion ---------- */""")
t = t.replace("__SOMBREADORES__", sombreadores.strip().replace("\n", "\n      "))
open(ruta, "w", encoding="utf8", newline="\n").write(t)
print("ok", len(t), t.count("Espejito"), t.count("rosas-espejo"))

c = open("construir_zoe.py", encoding="utf8").read()
c = c.replace('base = Image.open("rosas_base.png").convert("RGBA").resize((700, 300), Image.LANCZOS)\n', '')
c = c.replace('t = t.replace("__ROSAS_BASE__", en_linea(base, calidad=82))\n', '')
open("construir_zoe.py", "w", encoding="utf8", newline="\n").write(c)
