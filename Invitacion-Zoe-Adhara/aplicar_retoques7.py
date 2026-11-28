"""Septima ronda: Sigue el cuento siempre visible y recuadro fijo para confirmar asistencia."""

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


# --- Se quita el enlace que vivia solo en la segunda pantalla
cortar('<a class="abajo js-entrada" href="#cuento"', '</section>', '')

# --- Controles fijos
cambiar('<main>\n', '''<a class="ir-confirmar" id="irConfirmar" href="#confirmar">Confirmar asistencia</a>
<button class="abajo" id="abajo" type="button" aria-label="Sigue el cuento: bajar a la siguiente parte">
  <span>Sigue el cuento</span>
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 8 7 7 7-7"/></svg>
</button>

<main>
''')

# --- Estilos
cortar('.abajo{position:absolute!important;', '@media (min-aspect-ratio:1/1){\n  .inicio{align-items', '''.abajo{position:fixed;left:50%;bottom:calc(max(14px,env(safe-area-inset-bottom,0px)) + 76px);z-index:44;translate:-50% 0;appearance:none;border:0;background:rgba(38,0,2,.62);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border-radius:999px;padding:7px 18px 5px;display:grid;justify-items:center;gap:0;color:var(--nieve);font-family:var(--cuento);font-style:italic;font-size:17px;line-height:1.1;opacity:0;pointer-events:none;transition:opacity .5s var(--ease)}
html.abierto .abajo{opacity:1;pointer-events:auto;transition-delay:1s}
html.abierto .abajo.oculto{opacity:0;pointer-events:none;transition-delay:0s}
.abajo svg{width:34px;height:34px;display:block;margin-top:-1px;animation:rebote 1.3s ease-in-out infinite}
.abajo:hover svg{color:var(--rosa)}
.abajo:focus-visible{outline:3px solid var(--rosa);outline-offset:3px}
@keyframes rebote{50%{translate:0 7px}}
.ir-confirmar{position:fixed;top:max(12px,env(safe-area-inset-top,0px));right:max(12px,env(safe-area-inset-right,0px));z-index:46;padding:10px 14px;border-radius:10px;background:var(--nieve);color:var(--manzana);font-weight:700;font-size:13px;line-height:1.15;text-decoration:none;box-shadow:0 10px 24px -8px rgba(0,0,0,.6),inset 0 0 0 1.5px rgba(124,10,18,.32);opacity:0;pointer-events:none;translate:0 -10px;transition:opacity .45s var(--ease),translate .45s var(--ease),background .2s}
html.abierto .ir-confirmar{opacity:1;pointer-events:auto;translate:0 0;transition-delay:.9s,.9s,0s}
html.abierto .ir-confirmar.oculto{opacity:0;pointer-events:none;translate:0 -10px;transition-delay:0s}
.ir-confirmar:hover{background:var(--rosa)}
.ir-confirmar:focus-visible{outline:3px solid var(--rosa);outline-offset:3px}
@media (max-aspect-ratio:1/1){.inicio{padding-top:clamp(58px,8vh,72px)!important}}
''')
cambiar('  .abajo{left:max(7vw,16px);right:auto;margin-inline:0;justify-items:start}\n', '')

# --- Comportamiento
cambiar("""    velo.style.setProperty('--borde', mezcla[4].toFixed(3));
""", """    velo.style.setProperty('--borde', mezcla[4].toFixed(3));
    /* El recuadro y la flecha se apartan al llegar a la confirmacion; la flecha tambien al final */
    var rc = $('confirmar').getBoundingClientRect();
    var enConfirmar = rc.top < vh * .72 && rc.bottom > vh * .28;
    var alFinal = scrollY + vh >= document.documentElement.scrollHeight - 60;
    $('irConfirmar').classList.toggle('oculto', enConfirmar || !$('gracias').hidden);
    $('abajo').classList.toggle('oculto', enConfirmar || alFinal);
""")
cambiar("""  addEventListener('scroll', recorrido, {passive: true});
""", """  addEventListener('scroll', recorrido, {passive: true});
  $('abajo').addEventListener('click', function(){
    /* Baja al siguiente capitulo, saltando el espacio que solo muestra la foto */
    var vh = innerHeight;
    var siguiente = tramos.map(function(x){ return x.el; }).filter(function(el){
      return !el.classList.contains('respiro') && el.getBoundingClientRect().top > vh * .12;
    })[0];
    if(siguiente) siguiente.scrollIntoView({block: 'start'});
  });
""")
open(ruta, "w", encoding="utf8", newline="\n").write(t)
print("ok", t.count('class="abajo'), t.count('href="#cuento"'))
