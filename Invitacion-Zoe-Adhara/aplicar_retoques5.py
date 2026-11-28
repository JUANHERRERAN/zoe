"""Quinta ronda: tarjetas que giran como contador y el texto nuevo de la segunda pantalla."""

ruta = "zoe_plantilla.html"
t = open(ruta, encoding="utf8").read()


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


# --- Texto de la segunda pantalla
cortar('<p class="linea-rotulo js-entrada" style="--d:0">', '<p class="dia js-entrada"', '''<p class="linea-rotulo js-entrada" style="--d:0">La dulce espera está por terminar</p>
    <p class="linea js-entrada" style="--d:1">Por ese motivo</p>
    <h2 class="padres-nombres js-entrada" id="titulo" tabindex="-1" style="--d:2">Juan Felipe y Catalina</h2>
    <p class="linea js-entrada" style="--d:3">Te invitan al baby shower de nuestra princesita que viene en camino</p>
    <p class="firma-zoe js-entrada" style="--d:4">ZOE ADHARA</p>
    ''')
cambiar('<p class="dia js-entrada" style="--d:4">', '<p class="dia js-entrada" style="--d:5">')
cambiar('<a class="abajo js-entrada" href="#cuento" style="--d:5">', '<a class="abajo js-entrada" href="#cuento" style="--d:6">')
cambiar('.linea-rotulo{font-weight:600;font-size:clamp(11px,1.5vw,13px);letter-spacing:.32em;', '.linea-rotulo{font-weight:600;font-size:clamp(10px,2.7vw,13px);letter-spacing:.2em;')
cambiar('font-size:clamp(30px,min(8.6vw,4.7vh),62px);line-height:1.08;max-width:13em;margin-block:.14em .08em;', 'font-size:clamp(28px,min(8.2vw,4.5vh),62px);line-height:1.08;max-width:13em;margin-block:.06em .08em;')
cambiar('.firma-zoe{font-family:var(--cuento);font-style:italic;color:var(--nieve);font-size:clamp(32px,min(9.6vw,5vh),66px);line-height:1.1;margin-top:.12em}', '.firma-zoe{font-family:var(--cuento);color:var(--nieve);font-size:clamp(28px,min(8.6vw,4.6vh),60px);letter-spacing:.04em;line-height:1.1;margin-top:.1em}')
cambiar('.linea{font-family:var(--cuento);font-style:italic;color:var(--rosa);font-size:clamp(19px,min(5.2vw,2.8vh),32px);line-height:1.16;max-width:15em;', '.linea{font-family:var(--cuento);font-style:italic;color:var(--rosa);font-size:clamp(17px,min(4.8vw,2.6vh),30px);line-height:1.16;max-width:19em;')
cambiar('.firma-zoe{font-size:clamp(36px,min(4.2vw,7.6vh),68px)}', '.firma-zoe{font-size:clamp(34px,min(3.8vw,7vh),60px)}')
cambiar('.padres-nombres{max-width:9.5em;font-size:clamp(38px,min(4.6vw,8.2vh),76px)}', '.padres-nombres{max-width:11em;font-size:clamp(36px,min(4.4vw,8vh),70px)}')
cambiar('.linea{font-size:clamp(20px,min(2.2vw,4vh),32px)}', '.linea{font-size:clamp(20px,min(2.2vw,4vh),30px);max-width:17em}')

# --- Tarjetas: estilos
cortar('/* El espejo portal */', '/* Detalles */', '''/* Tarjetas que giran */
.pared{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(12px,4vw,20px);width:min(100%,430px)}
.tarj{display:grid;justify-items:center;gap:9px;min-width:0}
.tarj span.et{font-weight:700;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--rosa)}
.flip{position:relative;width:100%;aspect-ratio:1.28;perspective:800px;border-radius:16px;box-shadow:0 18px 26px -10px rgba(0,0,0,.72),0 0 0 2px rgba(255,255,255,.55),0 0 0 4px #7c0a12;font-family:var(--cuento);font-size:clamp(58px,17vw,84px);line-height:1;color:var(--manzana)}
.mitad{position:absolute;left:0;right:0;height:50%;overflow:hidden;background:linear-gradient(180deg,#fffafa,#fbe3ea);display:block}
.mitad span{position:absolute;left:0;right:0;height:200%;display:grid;place-items:center;font-variant-numeric:lining-nums tabular-nums}
.arr{top:0;border-radius:16px 16px 0 0;transform-origin:50% 100%}
.arr span{top:0}
.aba{bottom:0;border-radius:0 0 16px 16px;transform-origin:50% 0;background:linear-gradient(180deg,#f4d3dd,#fffafa)}
.aba span{bottom:0}
.flip::after{content:"";position:absolute;left:0;right:0;top:calc(50% - 1px);height:2px;background:#7c0a12;z-index:4}
.cae{z-index:3;backface-visibility:hidden}
.cae.arr{animation:caer .32s ease-in both}
.cae.aba{animation:subir .32s .32s ease-out both}
@keyframes caer{to{transform:rotateX(-90deg)}}
@keyframes subir{from{transform:rotateX(90deg)}to{transform:rotateX(0)}}
.pie-contador{font-family:var(--fina);font-style:italic;font-weight:500;font-size:clamp(24px,3.8vw,32px);line-height:1.2;color:var(--rosa)}
.gran-dia{display:none;font-family:var(--cuento);font-style:italic;font-size:clamp(38px,9vw,60px);line-height:1.08;text-align:center;color:var(--nieve)}
#contador.fin .pared,#contador.fin .pie-contador{display:none}
#contador.fin .gran-dia{display:block}

''')

# --- Tarjetas: estructura
cortar('<section class="capitulo oscuro" aria-label="Cuenta regresiva"', '<div class="respiro"', '''<section class="capitulo oscuro" id="contador" aria-label="Cuenta regresiva" data-velo="66,0,1,.9,.55">
    <div class="ramo sup-izq" aria-hidden="true"></div>
    <div class="ramo inf-der" aria-hidden="true"></div>
    <div class="dentro">
      <div class="pared" role="timer" id="reloj" data-b>
        <div class="tarj"><div class="flip" data-f="d" aria-hidden="true"></div><span class="et" id="t-d">Días</span></div>
        <div class="tarj"><div class="flip" data-f="h" aria-hidden="true"></div><span class="et" id="t-h">Horas</span></div>
        <div class="tarj"><div class="flip" data-f="m" aria-hidden="true"></div><span class="et" id="t-m">Minutos</span></div>
        <div class="tarj"><div class="flip" data-f="s" aria-hidden="true"></div><span class="et" id="t-s">Segundos</span></div>
      </div>
      <p class="pie-contador" data-b>Ya casi llega el gran día</p>
      <p class="gran-dia">¡Hoy es el gran día!</p>
    </div>
  </section>

  ''')

# --- Tarjetas: comportamiento
cortar('  /* ---------- Espejo: contador exacto', '  /* ---------- Confirmacion ---------- */', """  /* ---------- Contador exacto, calculado siempre desde el reloj ---------- */
  var meta = new Date(EVENTO).getTime(), flips = {}, ultimoAria = '';
  function dos(n){ return (n < 10 ? '0' : '') + n; }
  document.querySelectorAll('.flip').forEach(function(f){
    f.innerHTML = '<div class="mitad arr fija"><span></span></div><div class="mitad aba fija"><span></span></div>';
    flips[f.dataset.f] = {el: f, val: null};
  });
  function cambiarTarjeta(k, txt){
    var o = flips[k];
    if(o.val === txt) return;
    var f = o.el, viejo = o.val;
    o.val = txt;
    f.querySelector('.arr.fija span').textContent = txt;
    if(viejo === null || quieto || document.hidden){ f.querySelector('.aba.fija span').textContent = txt; return; }
    f.querySelectorAll('.cae').forEach(function(e){ e.remove(); });
    var ar = document.createElement('div'); ar.className = 'mitad arr cae'; ar.appendChild(document.createElement('span')).textContent = viejo;
    var ab = document.createElement('div'); ab.className = 'mitad aba cae'; ab.appendChild(document.createElement('span')).textContent = txt;
    f.appendChild(ar); f.appendChild(ab);
    setTimeout(function(){
      if(o.val === txt) f.querySelector('.aba.fija span').textContent = txt;
      ar.remove(); ab.remove();
    }, 660);
  }
  function tic(){
    var falta = meta - Date.now();
    if(falta <= 0){ $('contador').classList.add('fin'); return; }
    var s = Math.floor(falta / 1000);
    var d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), mi = Math.floor(s % 3600 / 60), se = s % 60;
    cambiarTarjeta('d', dos(d)); cambiarTarjeta('h', dos(h)); cambiarTarjeta('m', dos(mi)); cambiarTarjeta('s', dos(se));
    $('t-d').textContent = d === 1 ? 'Día' : 'Días';
    $('t-h').textContent = h === 1 ? 'Hora' : 'Horas';
    $('t-m').textContent = mi === 1 ? 'Minuto' : 'Minutos';
    $('t-s').textContent = se === 1 ? 'Segundo' : 'Segundos';
    var aria = 'Faltan ' + d + (d === 1 ? ' día, ' : ' días, ') + h + (h === 1 ? ' hora y ' : ' horas y ') + mi + (mi === 1 ? ' minuto' : ' minutos');
    if(aria !== ultimoAria){ $('reloj').setAttribute('aria-label', aria); ultimoAria = aria; }
    /* Se alinea con el cambio exacto de segundo para que nunca se atrase ni salte */
    setTimeout(tic, (falta % 1000) + 12);
  }
  tic();

""")

open(ruta, "w", encoding="utf8", newline="\n").write(t)
for x in ("espejo", "Espejo", "aguaLienzo", "cristal", "Mis papás", "Angie"):
    print(x, t.count(x))
