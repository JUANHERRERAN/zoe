"""Sexta ronda: datos reales del evento, detalles antes del contador y confirmacion en rojo."""

ruta = "zoe_plantilla.html"
t = open(ruta, encoding="utf8").read()
MAPA = "https://www.google.com/maps/search/?api=1&amp;query=Edificio%20Tur%C3%ADn%2C%20Cra.%2033%20%237-56%2C%20Pasto%2C%20Nari%C3%B1o"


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


# --- Nombre y hora real
cambiar("Juan Felipe y Angie Catalina</p>", "Juan Felipe y Catalina</p>")
cambiar("var EVENTO = '2026-12-06T00:00:00-05:00';", "var EVENTO = '2026-12-06T15:30:00-05:00';")

# --- Detalles: datos reales y antes del contador
a = t.index('<section class="capitulo claro" aria-labelledby="t-detalles"')
b = t.index('<section class="capitulo claro" id="confirmar"', a)
t = t[:a] + t[b:]
detalles = f'''<section class="capitulo oscuro" aria-labelledby="t-detalles" data-velo="38,0,2,.88,.7">
    <div class="ramo sup-der" aria-hidden="true"></div>
    <div class="ramo inf-izq" aria-hidden="true"></div>
    <div class="dentro">
      <p class="etiqueta" data-b>Los detalles</p>
      <h2 class="titular" id="t-detalles" data-b>Te esperamos</h2>
      <div class="adorno" data-b aria-hidden="true"><i></i></div>
      <ul class="datos">
        <li data-b><span>Fecha</span><b>Domingo 6 de diciembre de 2026</b></li>
        <li data-b><span>Hora</span><b>3:30 p.m.</b></li>
        <li data-b><span>Lugar</span><b>Salón comunal, Edificio Turín</b><small>Edificio Turín, Cra. 33 #7-56, Pasto, Nariño</small>
          <a class="mapa" href="{MAPA}" target="_blank" rel="noopener noreferrer">Abrir en Google Maps</a></li>
        <li data-b><b>Lluvia de sobres</b></li>
      </ul>
    </div>
  </section>

  '''
a = t.index('<section class="capitulo oscuro" id="contador"')
t = t[:a] + detalles + t[a:]

# --- Confirmacion: solo el titulo, sobre rojo
cortar('<section class="capitulo claro" id="confirmar"', '<form id="formulario"', '''<section class="capitulo oscuro" id="confirmar" aria-labelledby="t-confirmar" data-velo="66,0,1,.9,.55">
    <div class="ramo sup-der" aria-hidden="true"></div>
    <div class="dentro">
      <h2 class="titular confirma" id="t-confirmar" data-b>CONFIRMA TU ASISTENCIA</h2>
      ''')

# --- Estilos de la parte roja
cortar('.datos span{', '/* Confirmacion */', '''.datos span{font-size:12px;font-weight:700;letter-spacing:.28em;text-transform:uppercase;color:var(--rosa)}
.datos b{font-family:var(--fina);font-weight:600;font-size:clamp(25px,4vw,34px);line-height:1.16;text-wrap:balance;color:var(--nieve)}
.datos small{font-size:15px;line-height:1.4;color:var(--rosa);text-wrap:balance;max-width:24em}
.mapa{margin-top:10px;display:inline-block;padding:11px 22px;border-radius:999px;background:var(--nieve);color:var(--manzana);font-weight:700;font-size:14px;text-decoration:none;transition:scale .25s var(--ease),background .25s}
.mapa:hover{scale:1.04;background:var(--rosa)}
.mapa:focus-visible{outline:3px solid var(--rosa);outline-offset:3px}

''')
cambiar('h2.titular{font-size:clamp(40px,7.4vw,66px)}', 'h2.titular{font-size:clamp(40px,7.4vw,66px)}\nh2.titular.confirma{font-family:var(--cuento);font-style:normal;font-size:clamp(28px,6vw,48px);letter-spacing:.03em}')
cambiar('label,.rotulo{display:block;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin-bottom:7px;color:var(--manzana);padding:0}', 'label,.rotulo{display:block;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin-bottom:7px;color:var(--rosa);padding:0}')
cambiar('input[type=text],textarea{width:100%;border:0;border-bottom:1.5px solid var(--manzana-luz);border-radius:12px 12px 2px 2px;background:rgba(255,255,255,.62);', 'input[type=text],textarea{width:100%;border:0;border-radius:12px;background:var(--nieve);')
cambiar('input[type=text]:focus,textarea:focus{outline:none;background:#fff;box-shadow:0 0 0 3px var(--cielo-hondo)}', 'input[type=text]:focus,textarea:focus{outline:none;background:#fff;box-shadow:0 0 0 3px var(--rosa-viva)}')
cambiar('border-radius:14px;background:rgba(255,255,255,.62);cursor:pointer;', 'border-radius:14px;background:var(--nieve);color:var(--manzana);cursor:pointer;')
cambiar('.opciones input:checked+label{background:linear-gradient(120deg,#260002,#7c0a12);color:var(--nieve);scale:1.02;box-shadow:0 12px 24px -10px rgba(38,0,2,.75)}', '.opciones input:checked+label{background:var(--rosa);color:var(--manzana);scale:1.02;box-shadow:0 0 0 3px var(--nieve)}')
cambiar('.opciones input:focus-visible+label{outline:3px solid var(--cielo-hondo);', '.opciones input:focus-visible+label{outline:3px solid var(--rosa-viva);')
cambiar('.contador-personas{display:inline-flex;align-items:center;gap:6px;background:rgba(255,255,255,.62);', '.contador-personas{display:inline-flex;align-items:center;gap:6px;color:var(--manzana);background:var(--nieve);')
cambiar('.error{min-height:1.4em;font-weight:700;font-size:14px;color:var(--manzana-luz)}', '.error{min-height:1.4em;font-weight:700;font-size:14px;color:var(--rosa)}')
cambiar('padding:16px 26px;background:linear-gradient(120deg,#260002,#7c0a12 60%,#a21a2a);color:var(--nieve);', 'padding:16px 26px;background:var(--nieve);color:var(--manzana);')
cambiar('box-shadow:0 16px 30px -14px rgba(38,0,2,.8)}', 'box-shadow:0 16px 30px -14px rgba(0,0,0,.8)}')
cambiar('.otra{appearance:none;background:none;border:0;text-decoration:underline;text-underline-offset:3px;font-weight:700;font-size:15px;padding:6px;color:var(--manzana)}', '.otra{appearance:none;background:none;border:0;text-decoration:underline;text-underline-offset:3px;font-weight:700;font-size:15px;padding:6px;color:var(--nieve)}')

# --- Mensajes de gracias con la hora
cambiar("'Te esperamos el domingo 6 de diciembre.'", "'Te esperamos el domingo 6 de diciembre a las 3:30 p.m.'")
cambiar("' el domingo 6 de diciembre.')", "' el domingo 6 de diciembre a las 3:30 p.m.')")

open(ruta, "w", encoding="utf8", newline="\n").write(t)
print("Angie", t.count("Angie"), "acompañas", t.count("acompañas"), "Pronto", t.count("Pronto"))
orden = [t.index(x) for x in ('id="cuento"', 't-detalles"', 'id="contador"', 'class="respiro"', 'id="confirmar"', 'cierre"')]
print("orden correcto", orden == sorted(orden))
