"""Tercera ronda: portada solo con Mi Baby Shower, rosado unificado y letra fina en el interior."""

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


# --- Portada: identica, solo cambia lo que va arriba del boton
cortar('<p class="fecha-portada"><small>', '<button class="abrir"', '<h1 class="fecha-portada">Mi Baby Shower</h1>\n  ')
cambiar('.fecha-portada{font-family:var(--cuento);font-style:italic;', '.fecha-portada{font-weight:400;margin:0;font-family:var(--cuento);font-style:italic;')
cambiar('<h1 class="padres-nombres js-entrada"', '<h2 class="padres-nombres js-entrada"')
cambiar('Juan Felipe y Angie Catalina</h1>', 'Juan Felipe y Angie Catalina</h2>')

# --- Rosado en vez de azul claro en la parte oscura
cambiar('text-transform:uppercase;color:var(--cielo)}\n.padres-nombres', 'text-transform:uppercase;color:var(--rosa)}\n.padres-nombres')
cambiar('font-size:clamp(15px,min(4.4vw,2.4vh),22px);color:var(--cielo)}', 'font-size:clamp(15px,min(4.4vw,2.4vh),22px);color:var(--rosa)}')
cambiar('.dia::before,.dia::after{content:"";width:26px;height:1px;background:linear-gradient(90deg,transparent,var(--cielo))}', '.dia::before,.dia::after{content:"";width:26px;height:1px;background:linear-gradient(90deg,transparent,var(--rosa))}')
cambiar('.oscuro .adorno{color:var(--cielo)}', '.oscuro .adorno{color:var(--rosa)}')
cambiar('.cierre small{font-size:13px;color:var(--cielo);', '.cierre small{font-size:13px;color:var(--rosa);')

# --- Letra fina y elegante para el interior; la portada y la segunda pantalla conservan la suya
cambiar('family=DM+Serif+Display:ital@0;1&family=Mulish', 'family=DM+Serif+Display:ital@0;1&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Mulish')
cambiar('  --texto:Mulish,', '  --fina:"Cormorant Garamond",Georgia,"Times New Roman",serif;\n  --texto:Mulish,')
cortar('.titular{font-family:var(--cuento)', '.etiqueta{font-weight', '''.titular{font-family:var(--fina);font-style:italic;font-weight:500;line-height:1.06;letter-spacing:.005em;text-wrap:balance}
.claro .titular{color:var(--manzana)}
.oscuro .titular{color:var(--nieve)}
''')
cambiar('h2.titular{font-size:clamp(42px,8.6vw,76px)}', 'h2.titular{font-size:clamp(40px,7.4vw,66px)}')
cambiar('.relato{font-family:var(--cuento);font-style:italic;font-weight:500;font-size:clamp(22px,3.6vw,30px);line-height:1.4;', '.relato{font-family:var(--fina);font-style:italic;font-weight:500;font-size:clamp(24px,3.8vw,32px);line-height:1.34;')
cambiar('.relato em{font-style:italic;font-weight:700;color:var(--rosa)}', '.relato em{font-style:italic;font-weight:600;color:var(--rosa)}')
cambiar('.pregunta{font-family:var(--cuento);font-style:italic;font-weight:500;font-size:clamp(23px,3.8vw,31px);', '.pregunta{font-family:var(--fina);font-style:italic;font-weight:500;font-size:clamp(24px,3.8vw,32px);')
cambiar('.para{font-family:var(--cuento);font-style:italic;font-weight:500;font-size:clamp(12px,2.8vw,15px);', '.para{font-family:var(--fina);font-style:italic;font-weight:600;font-size:clamp(13px,3vw,16px);')
cortar('.datos b{font-family', '/* Confirmacion */', '''.datos b{font-family:var(--fina);font-weight:600;font-size:clamp(25px,4vw,34px);line-height:1.16;text-wrap:balance;color:var(--manzana)}
.datos b.pronto{font-style:italic;font-weight:500;color:var(--manzana-luz)}

''')
cambiar('.guia{font-family:var(--cuento);font-style:italic;font-size:clamp(20px,3vw,25px);line-height:1.34;font-weight:500;', '.guia{font-family:var(--fina);font-style:italic;font-size:clamp(22px,3.2vw,27px);line-height:1.3;font-weight:500;')
cambiar('cursor:pointer;font-family:var(--cuento);font-style:italic;font-weight:700;font-size:18px;line-height:1.1;letter-spacing:0;text-transform:none;', 'cursor:pointer;font-family:var(--texto);font-weight:600;font-size:16px;line-height:1.2;letter-spacing:.01em;text-transform:none;')
cambiar('color:var(--nieve);font-family:var(--cuento);font-style:italic;font-weight:700;font-size:19px;transition:scale .3s var(--ease),box-shadow .3s;width:100%;', 'color:var(--nieve);font-family:var(--texto);font-weight:600;font-size:16px;letter-spacing:.04em;transition:scale .3s var(--ease),box-shadow .3s;width:100%;')
cambiar('.contador-personas output{min-width:52px;text-align:center;font-family:var(--cuento);font-weight:700;font-size:25px;', '.contador-personas output{min-width:52px;text-align:center;font-family:var(--texto);font-weight:600;font-size:20px;')
cambiar('.gracias p{font-family:var(--cuento);font-style:italic;font-weight:500;font-size:22px;', '.gracias p{font-family:var(--fina);font-style:italic;font-weight:500;font-size:24px;')
cambiar('.fin-cuento{font-family:var(--cuento);font-style:italic;font-weight:500;font-size:clamp(23px,3.6vw,30px);', '.fin-cuento{font-family:var(--fina);font-style:italic;font-weight:500;font-size:clamp(25px,3.8vw,32px);')

open(ruta, "w", encoding="utf8", newline="\n").write(t)
print("ok", t.count("p-dias"), t.count("Mi Baby Shower"), t.count("<h1"))
