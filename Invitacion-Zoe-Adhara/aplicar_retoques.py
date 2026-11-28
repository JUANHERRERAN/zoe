"""Aplica sobre la plantilla los retoques de portada, reproductor, texto, rosas y letra."""
import re

ruta = "zoe_plantilla.html"
t = open(ruta, encoding="utf8").read()


def cambiar(viejo, nuevo, veces=1):
    global t
    n = t.count(viejo)
    if n < 1 or (veces and n != veces):
        raise SystemExit(f"No coincide ({n}): {viejo[:70]!r}")
    t = t.replace(viejo, nuevo)


def cortar(inicio, fin, nuevo=""):
    """Reemplaza desde inicio hasta justo antes de fin."""
    global t
    a = t.index(inicio)
    b = t.index(fin, a)
    t = t[:a] + nuevo + t[b:]


# --- Letra: femenina, con curvas, sin negritas falsas
cambiar('family=Playfair+Display:ital,wght@0,500;0,700;1,400;1,500;1,700;1,800&family=Mulish', 'family=DM+Serif+Display:ital@0;1&family=Mulish')
cambiar('--cuento:"Playfair Display",Georgia,"Times New Roman",serif;', '--cuento:"DM Serif Display",Georgia,"Times New Roman",serif;')
cambiar('  color-scheme:light;\n}', '  color-scheme:light;\n  --rosas:url(__ROSAS__);\n  --rosas-base:url(__ROSAS_BASE__);\n}')
cambiar('html{scroll-behavior:smooth;overflow-x:clip;background:var(--manzana)}', 'html{scroll-behavior:smooth;overflow-x:clip;background:var(--manzana);font-synthesis:none}')

# --- Portada: la muneca de fondo, fecha y contador arriba
cortar('/* Portada con telon */', '/* Palomas y polvo magico */', '''/* Portada: la foto de fondo, con fecha y contador arriba */
.telon{position:fixed;inset:0;z-index:60;overflow:hidden;display:flex;flex-direction:column;align-items:center;text-align:center;color:var(--nieve);padding:clamp(26px,5vh,54px) max(16px,env(safe-area-inset-right,0px)) clamp(22px,5vh,48px) max(16px,env(safe-area-inset-left,0px));background:linear-gradient(180deg,rgba(38,0,2,.94) 0,rgba(66,0,1,.8) 24%,rgba(66,0,1,0) 43%,rgba(66,0,1,0) 74%,rgba(38,0,2,.82) 100%);transition:opacity 1.3s var(--ease)}
.telon>*{position:relative;transition:transform 1.2s var(--ease),opacity .8s var(--ease)}
.telon .ramo{position:absolute}
.fecha-portada{font-family:var(--cuento);font-style:italic;font-size:clamp(30px,min(8.6vw,6.4vh),58px);line-height:1.08;color:var(--nieve)}
.fecha-portada small{display:block;font-family:var(--texto);font-style:normal;font-weight:600;font-size:clamp(11px,1.5vw,13px);letter-spacing:.32em;text-transform:uppercase;color:var(--cielo);margin-bottom:6px}
.reloj-portada{display:flex;align-items:flex-start;justify-content:center;gap:clamp(8px,3vw,22px);margin-top:clamp(10px,2.2vh,20px)}
.reloj-portada .unidad .cifras{font-size:clamp(38px,min(11vw,8vh),68px);color:var(--nieve)}
.reloj-portada .unidad small{font-size:clamp(9px,1.3vw,11px);letter-spacing:.16em;color:var(--rosa);margin-top:5px}
.reloj-portada .dos{color:var(--rosa);font-size:clamp(28px,min(8vw,6vh),50px)}
.gran-dia-portada{display:none;font-family:var(--cuento);font-style:italic;font-size:clamp(30px,8vw,52px);margin-top:12px}
.telon.fin .reloj-portada{display:none}
.telon.fin .gran-dia-portada{display:block}
.abrir{margin-top:auto;appearance:none;border:0;border-radius:999px;padding:16px 38px;background:var(--nieve);color:var(--manzana);font-family:var(--cuento);font-style:italic;font-size:21px;line-height:1.1;box-shadow:0 12px 30px rgba(0,0,0,.45);animation:llamar 2.4s 1s infinite}
@keyframes llamar{0%{box-shadow:0 12px 30px rgba(0,0,0,.45),0 0 0 0 rgba(191,227,250,.7)}70%,100%{box-shadow:0 12px 30px rgba(0,0,0,.45),0 0 0 20px rgba(191,227,250,0)}}
.telon.abriendo{opacity:0;pointer-events:none}
.telon.abriendo .fecha-portada,.telon.abriendo .reloj-portada,.telon.abriendo .gran-dia-portada{transform:translateY(-70px);opacity:0}
.telon.abriendo .abrir{transform:translateY(70px);opacity:0}
.destello{position:fixed;inset:0;z-index:59;background:radial-gradient(circle at 50% 46%,#fff 0,rgba(255,255,255,.75) 26%,rgba(255,255,255,0) 72%);opacity:0;pointer-events:none}
.telon.abriendo~.destello{animation:destello 1.6s ease-out}
@keyframes destello{0%{opacity:0}18%{opacity:.85}100%{opacity:0}}
@media (min-aspect-ratio:1/1){
  .telon{align-items:flex-start;text-align:left;padding-left:max(7vw,env(safe-area-inset-left,0px));background:linear-gradient(90deg,rgba(38,0,2,.94) 0,rgba(66,0,1,.84) 34%,rgba(66,0,1,0) 58%)}
  .reloj-portada{justify-content:flex-start}
  .abrir{margin-top:clamp(22px,5vh,48px)}
}

''')
cortar('/* Ramas de flor de manzano */', '/* Tipografia en degradado, nunca de un solo color */', '''/* Ramos de rosas */
.ramo{display:block;aspect-ratio:720/640;width:clamp(128px,31vw,440px);background:var(--rosas) 0 0/100% 100% no-repeat;pointer-events:none;animation:mecer 8s ease-in-out infinite alternate;transform-origin:50% 50%;z-index:0}
main .ramo{position:absolute}
.ramo.sup-izq{top:0;left:0}
.ramo.sup-der{top:0;right:0;scale:-1 1;animation-delay:-2.3s}
.ramo.inf-izq{bottom:0;left:0;scale:1 -1;animation-delay:-4s}
.ramo.inf-der{bottom:0;right:0;scale:-1 -1;animation-delay:-1.1s}
@keyframes mecer{from{rotate:-1deg}to{rotate:1.2deg}}

''')
t = re.sub(r'<svg class="rama ([a-z-]+)" viewBox="0 0 420 300"(?: aria-hidden="true")?><use href="#rama"/></svg>', r'<div class="ramo \1" aria-hidden="true"></div>', t)

# Portada en HTML
cortar('<div class="telon" id="telon">', '<div class="destello"', '''<div class="telon" id="telon">
  <p class="fecha-portada"><small>Baby Shower de Zoe Adhara</small>6 de diciembre</p>
  <div class="reloj-portada" aria-hidden="true">
    <div class="unidad"><span class="cifras" id="p-dias"></span><small id="p-dias-t">días</small></div>
    <span class="dos">:</span>
    <div class="unidad"><span class="cifras" id="p-horas"></span><small id="p-horas-t">horas</small></div>
    <span class="dos">:</span>
    <div class="unidad"><span class="cifras" id="p-minutos"></span><small>min</small></div>
    <span class="dos">:</span>
    <div class="unidad"><span class="cifras" id="p-segundos"></span><small>seg</small></div>
  </div>
  <p class="gran-dia-portada">¡Hoy es el gran día!</p>
  <button class="abrir" id="abrir" type="button">Abrir invitación</button>
</div>
''')

# --- Inicio con el texto del ejemplo y la fecha de ultima
cortar('<p class="baby js-entrada" style="--d:0">', '<a class="abajo js-entrada"', '''<p class="linea js-entrada" style="--d:0">Mis papás</p>
    <h1 class="titular padres-nombres js-entrada" id="titulo" tabindex="-1" style="--d:1">Juan Felipe &amp; Angie Catalina</h1>
    <p class="linea js-entrada" style="--d:2">te invitan a celebrar<br>mi Baby Shower</p>
    <p class="firma-zoe js-entrada" style="--d:3">Zoe Adhara</p>
    <p class="dia js-entrada" style="--d:4">Domingo 6 de diciembre</p>
    ''')
cortar('.baby{font-family', '.dia{margin-top', '''.linea{font-family:var(--cuento);font-size:clamp(19px,min(5.2vw,2.9vh),30px);line-height:1.14;color:#8a5a2e}
.padres-nombres{font-size:clamp(29px,min(8.4vw,4.5vh),60px);max-width:13em;margin-block:.08em}
.firma-zoe{font-family:var(--cuento);font-style:italic;font-size:clamp(30px,min(9vw,4.9vh),62px);line-height:1.1;margin-top:.1em;color:var(--manzana);-webkit-background-clip:text;background-clip:text;background-image:linear-gradient(100deg,#7c0a12,#c9607a);-webkit-text-fill-color:transparent}
''')
cortar('.dia{margin-top', '.abajo{position', '''.dia{margin-top:4px;display:flex;align-items:center;gap:10px;font-family:var(--cuento);font-size:clamp(15px,min(4.4vw,2.4vh),21px);color:var(--manzana)}
.dia::before,.dia::after{content:"";width:26px;height:1px;background:linear-gradient(90deg,transparent,var(--manzana))}
.dia::after{scale:-1 1}
''')
cambiar('.abajo{position:absolute!important;bottom:clamp(14px,3vh,28px);', '.abajo{position:absolute!important;bottom:92px;')
cortar('  .baby{font-size:clamp(40px,min(5vw,9vh),84px)}', '  .abajo{left:max(7vw,16px)', '  .padres-nombres{max-width:9.5em;font-size:clamp(36px,min(4.5vw,8vh),72px)}\n  .linea{font-size:clamp(20px,min(2.2vw,4vh),32px)}\n  .firma-zoe{font-size:clamp(34px,min(4.2vw,7.4vh),66px)}\n')
cambiar('.inicio{position:relative;min-height:100vh;min-height:100svh;display:flex;flex-direction:column;align-items:center;text-align:center;overflow:hidden;padding-block:clamp(22px,4vh,44px) 20px;', '.inicio{position:relative;min-height:100vh;min-height:100svh;display:flex;flex-direction:column;align-items:center;text-align:center;overflow:hidden;padding-block:clamp(14px,2.6vh,34px) 20px;')
cambiar('.inicio>:not(.rama){position:relative;z-index:1}', '.inicio>:not(.ramo){position:relative;z-index:1}')

# --- Espejo: rosas en la base en lugar de flores
cortar('          <use href="#florBlanca" x="12" y="442"', '        </svg>\n        <div class="cristal"', '')
cambiar('<div class="cristal" role="timer" id="cristal">', '<div class="rosas-espejo" aria-hidden="true"></div>\n        <div class="cristal" role="timer" id="cristal">')
cambiar('@keyframes reflejo{', '.rosas-espejo{position:absolute;left:4%;right:4%;bottom:-3%;aspect-ratio:560/240;background:var(--rosas-base) center/100% 100% no-repeat;z-index:2;pointer-events:none}\n@keyframes reflejo{')

# --- Definiciones que ya no se usan
cortar('    <symbol id="manzana"', '  </defs>', '')
for g in ('mPiel', 'mHoja', 'mTallo', 'pRosa', 'pBlanca', 'pCielo', 'gRama', 'gHojita'):
    t = re.sub(r'\s*<(radialGradient|linearGradient) id="' + g + r'".*?</\1>', '', t, count=1, flags=re.S)
cortar('.manzana-grande', '.manzana-grande', '') if False else None

# --- Reproductor
cambiar('/* Tipografia en degradado', '''/* Reproductor de musica */
.musica{position:fixed;left:50%;bottom:max(14px,env(safe-area-inset-bottom,0px));z-index:45;translate:-50% 140%;width:min(460px,calc(100vw - 24px));display:grid;grid-template-columns:auto 1fr;align-items:center;gap:6px 12px;padding:9px 16px 9px 10px;border-radius:24px;color:var(--nieve);background:rgba(38,0,2,.8);-webkit-backdrop-filter:blur(16px) saturate(150%);backdrop-filter:blur(16px) saturate(150%);box-shadow:0 18px 40px -14px rgba(0,0,0,.65),inset 0 0 0 1px rgba(249,211,223,.24);transition:translate .9s var(--ease) .9s}
html.abierto .musica{translate:-50% 0}
.mandos{display:flex;align-items:center;gap:2px}
.mandos button{appearance:none;border:0;background:none;color:inherit;display:grid;place-items:center;width:40px;height:40px;border-radius:50%;padding:0;transition:background .2s,scale .2s var(--ease)}
.mandos button:hover{background:rgba(255,255,255,.14)}
.mandos button:active{scale:.9}
.mandos button:focus-visible{outline:2px solid var(--cielo);outline-offset:1px}
.mandos svg{width:23px;height:23px;display:block}
.mandos .tocar{width:46px;height:46px;background:var(--nieve);color:var(--manzana)}
.mandos .tocar:hover{background:var(--rosa)}
.mandos .tocar svg{width:22px;height:22px}
.pista{min-width:0;display:grid;gap:2px}
.pista-datos{display:flex;align-items:baseline;justify-content:space-between;gap:8px;font-size:12px;line-height:1.2}
.pista-datos b{font-family:var(--cuento);font-style:italic;font-weight:400;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pista-datos span{flex:none;color:var(--rosa);font-variant-numeric:tabular-nums}
.barra{appearance:none;-webkit-appearance:none;display:block;width:100%;height:18px;margin:0;background:none;cursor:pointer;--p:0%}
.barra::-webkit-slider-runnable-track{height:4px;border-radius:4px;background:linear-gradient(90deg,var(--rosa) var(--p),rgba(255,255,255,.26) var(--p))}
.barra::-moz-range-track{height:4px;border-radius:4px;background:rgba(255,255,255,.26)}
.barra::-moz-range-progress{height:4px;border-radius:4px;background:var(--rosa)}
.barra::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;margin-top:-5px;border-radius:50%;background:var(--nieve);border:0;box-shadow:0 1px 5px rgba(0,0,0,.45)}
.barra::-moz-range-thumb{width:14px;height:14px;border-radius:50%;background:var(--nieve);border:0}
.barra:focus-visible{outline:2px solid var(--cielo);outline-offset:2px;border-radius:6px}
@media (max-width:420px){.mandos button{width:36px;height:36px}.mandos .tocar{width:42px;height:42px}.musica{gap:6px 8px;padding-right:13px}}

/* Tipografia en degradado''')
cambiar('<main>\n', '''<audio id="audio" preload="metadata" src="musica.mp3"></audio>
<section class="musica" id="musica" aria-label="Música de la invitación">
  <div class="mandos">
    <button type="button" id="atras" aria-label="Retroceder 10 segundos"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5v5h5"/><path d="M4.6 10A8 8 0 1 1 4 13"/><path d="M10.5 10.5 9.3 11.4V16M14.4 10.5c-1.2 0-1.7 1-1.7 2.8s.5 2.7 1.7 2.7 1.7-1 1.7-2.7-.5-2.8-1.7-2.8Z" stroke-width="1.3"/></svg></button>
    <button type="button" class="tocar" id="tocar" aria-label="Reproducir"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path id="icono" d="M8 5.5v13a1 1 0 0 0 1.5.86l10.5-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5Z"/></svg></button>
    <button type="button" id="adelante" aria-label="Adelantar 10 segundos"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 5v5h-5"/><path d="M19.4 10A8 8 0 1 0 20 13"/><path d="M9.5 10.5 8.3 11.4V16M13.4 10.5c-1.2 0-1.7 1-1.7 2.8s.5 2.7 1.7 2.7 1.7-1 1.7-2.7-.5-2.8-1.7-2.8Z" stroke-width="1.3"/></svg></button>
  </div>
  <div class="pista">
    <div class="pista-datos"><b>Sonreír y cantar</b><span id="tiempo">0:00 / 0:00</span></div>
    <input class="barra" id="barra" type="range" min="0" max="1000" value="0" step="1" aria-label="Avanzar por la canción">
  </div>
</section>

<main>
''')

# --- Comportamiento
cortar("  /* ---------- Telon: dos hojas", "  /* ---------- Recorrido", """  /* ---------- Portada ---------- */
  var telon = $('telon');
  $('abrir').addEventListener('click', function(){
    if(telon.classList.contains('abriendo')) return;
    telon.classList.add('abriendo');
    html.classList.remove('cerrado');
    html.classList.add('abierto');
    scrollTo(0, 0);
    recorrido();
    tocarMusica();
    bandada(16, innerWidth / 2, innerHeight * .46);
    iniciarPetalos();
    programarPalomas();
    setTimeout(function(){
      telon.remove();
      $('titulo').focus({preventScroll: true});
    }, quieto ? 50 : 1500);
  });

  /* ---------- Reproductor ---------- */
  var audio = $('audio'), barra = $('barra');
  var ICONO_TOCAR = 'M8 5.5v13a1 1 0 0 0 1.5.86l10.5-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5Z';
  var ICONO_PAUSA = 'M7 4.5h3.2a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1v-13a1 1 0 0 1 1-1Zm6.8 0H17a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-3.2a1 1 0 0 1-1-1v-13a1 1 0 0 1 1-1Z';
  function minutos(s){
    if(!isFinite(s) || s < 0) s = 0;
    var m = Math.floor(s / 60), r = Math.floor(s % 60);
    return m + ':' + (r < 10 ? '0' : '') + r;
  }
  function pintarMusica(){
    var d = audio.duration, c = audio.currentTime, f = isFinite(d) && d > 0 ? c / d : 0;
    if(!barra.dataset.moviendo) barra.value = Math.round(f * 1000);
    barra.style.setProperty('--p', (barra.value / 10) + '%');
    barra.setAttribute('aria-valuetext', minutos(c) + ' de ' + minutos(d));
    $('tiempo').textContent = minutos(c) + ' / ' + minutos(d);
  }
  function pintarBoton(){
    var parado = audio.paused;
    $('icono').setAttribute('d', parado ? ICONO_TOCAR : ICONO_PAUSA);
    $('tocar').setAttribute('aria-label', parado ? 'Reproducir' : 'Pausar');
  }
  function tocarMusica(){ var p = audio.play(); if(p && p.catch) p.catch(pintarBoton); }
  function saltar(s){
    if(!isFinite(audio.duration)) return;
    audio.currentTime = Math.max(0, Math.min(audio.duration, audio.currentTime + s));
    pintarMusica();
  }
  $('tocar').addEventListener('click', function(){ if(audio.paused) tocarMusica(); else audio.pause(); });
  $('atras').addEventListener('click', function(){ saltar(-10); });
  $('adelante').addEventListener('click', function(){ saltar(10); });
  barra.addEventListener('input', function(){
    barra.dataset.moviendo = '1';
    barra.style.setProperty('--p', (barra.value / 10) + '%');
    if(isFinite(audio.duration)) $('tiempo').textContent = minutos(barra.value / 1000 * audio.duration) + ' / ' + minutos(audio.duration);
  });
  barra.addEventListener('change', function(){
    delete barra.dataset.moviendo;
    if(isFinite(audio.duration)) audio.currentTime = barra.value / 1000 * audio.duration;
    pintarMusica();
  });
  ['timeupdate', 'loadedmetadata', 'durationchange', 'seeked'].forEach(function(n){ audio.addEventListener(n, pintarMusica); });
  ['play', 'pause', 'ended'].forEach(function(n){ audio.addEventListener(n, pintarBoton); });
  audio.addEventListener('error', function(){ $('musica').hidden = true; });

""")

# Contador en portada y espejo a la vez
cambiar("""    if(falta <= 0){ $('espejo').classList.add('fin'); $('cristal').setAttribute('aria-label', '¡Hoy es el gran día!'); return; }""",
        """    if(falta <= 0){
      $('espejo').classList.add('fin');
      if($('telon')) $('telon').classList.add('fin');
      $('cristal').setAttribute('aria-label', '¡Hoy es el gran día!');
      return;
    }""")
cambiar("""    pintarCifras($('segundos'), 's', se, 2);
""", """    pintarCifras($('segundos'), 's', se, 2);
    if($('p-dias')){
      pintarCifras($('p-dias'), 'pd', d, 2);
      pintarCifras($('p-horas'), 'ph', h, 2);
      pintarCifras($('p-minutos'), 'pm', mi, 2);
      pintarCifras($('p-segundos'), 'ps', se, 2);
      rotulo('p-dias-t', d, 'día', 'días');
      rotulo('p-horas-t', h, 'hora', 'horas');
    }
""")

open(ruta, "w", encoding="utf8", newline="\n").write(t)
print("ok", len(t))
for prohibido in ("#manzana", "#rama", "rama ", "Érase", "Playfair", "baby js", "padres js"):
    print(prohibido, t.count(prohibido))
