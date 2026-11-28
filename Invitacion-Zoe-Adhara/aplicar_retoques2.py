"""Segunda ronda: solo rosas rojas y la pantalla interior con el mismo estilo de la portada."""

# --- Rosas: todas rojas, puntitos blancos, hojas verdes intactas
r = open("pintar_rosas.py", encoding="utf8").read()
for viejo in ('rosa(95, 300, 88, 40, "p")', 'rosa(310, 95, 92, 110, "p")', 'rosa(190, 120, 70, 30, "p")', 'rosa(370, 120, 70, 140, "p")'):
    assert viejo in r, viejo
    r = r.replace(viejo, viejo.replace('"p"', '"r"'))
r = r.replace('"#bfe3fa"', '"#ffffff"').replace('"#f9d3df"', '"#ffffff"')
open("pintar_rosas.py", "w", encoding="utf8", newline="\n").write(r)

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


# --- Texto: la "y" reemplaza al signo y todo sigue el estilo de la portada
cortar('<p class="linea js-entrada" style="--d:0">', '<a class="abajo js-entrada"', '''<p class="linea-rotulo js-entrada" style="--d:0">Mis papás</p>
    <h1 class="padres-nombres js-entrada" id="titulo" tabindex="-1" style="--d:1">Juan Felipe y Angie Catalina</h1>
    <p class="linea js-entrada" style="--d:2">te invitan a celebrar mi Baby Shower</p>
    <p class="firma-zoe js-entrada" style="--d:3">Zoe Adhara</p>
    <p class="dia js-entrada" style="--d:4">Domingo 6 de diciembre</p>
    ''')
cambiar('Juan Felipe &amp; Angie Catalina</p>', 'Juan Felipe y Angie Catalina</p>')

cortar('.linea{font-family', '.abajo{position', '''.linea-rotulo{font-weight:600;font-size:clamp(11px,1.5vw,13px);letter-spacing:.32em;text-transform:uppercase;color:var(--cielo)}
.padres-nombres{font-family:var(--cuento);font-style:italic;font-weight:400;color:var(--nieve);font-size:clamp(30px,min(8.6vw,4.7vh),62px);line-height:1.08;max-width:13em;margin-block:.14em .08em;text-wrap:balance}
.linea{font-family:var(--cuento);font-style:italic;color:var(--rosa);font-size:clamp(19px,min(5.2vw,2.8vh),32px);line-height:1.16;max-width:15em;text-wrap:balance}
.firma-zoe{font-family:var(--cuento);font-style:italic;color:var(--nieve);font-size:clamp(32px,min(9.6vw,5vh),66px);line-height:1.1;margin-top:.12em}
.dia{margin-top:4px;display:flex;align-items:center;gap:10px;font-family:var(--cuento);font-style:italic;font-size:clamp(15px,min(4.4vw,2.4vh),22px);color:var(--cielo)}
.dia::before,.dia::after{content:"";width:26px;height:1px;background:linear-gradient(90deg,transparent,var(--cielo))}
.dia::after{scale:-1 1}
''')
# Mismo velo rojo de la portada, para que al abrir no cambie de mundo
cambiar('.inicio{position:relative;min-height:100vh;min-height:100svh;display:flex;', '.inicio{background:linear-gradient(180deg,rgba(38,0,2,.94) 0,rgba(66,0,1,.84) 30%,rgba(66,0,1,0) 47%);position:relative;min-height:100vh;min-height:100svh;display:flex;')
cambiar('text-decoration:none;color:var(--manzana);font-family:var(--cuento);font-style:italic;font-weight:700;font-size:15px;text-shadow:0 0 12px rgba(255,250,250,.9)}', 'text-decoration:none;color:var(--nieve);font-family:var(--cuento);font-style:italic;font-size:16px;text-shadow:0 1px 10px rgba(38,0,2,.95)}')
cortar('  .padres-nombres{max-width:9.5em;', '  .abajo{left:max(7vw,16px)', '''  .inicio{background:linear-gradient(90deg,rgba(38,0,2,.94) 0,rgba(66,0,1,.84) 34%,rgba(66,0,1,0) 58%)}
  .inicio .ramo.sup-izq{display:none}
  .padres-nombres{max-width:9.5em;font-size:clamp(38px,min(4.6vw,8.2vh),76px)}
  .linea{font-size:clamp(20px,min(2.2vw,4vh),32px)}
  .firma-zoe{font-size:clamp(36px,min(4.2vw,7.6vh),68px)}
  .ramo{width:clamp(128px,24vw,400px)}
''')

open(ruta, "w", encoding="utf8", newline="\n").write(t)
print("ok", t.count("&amp;"), t.count("linea js"), t.count('"p"'))
