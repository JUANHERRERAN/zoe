"""Une la plantilla con la foto y las rosas, y genera la pagina lista para Vercel en publicar/."""
import base64
import io
import shutil

from PIL import Image


def en_linea(im, tipo="webp", calidad=86):
    b = io.BytesIO()
    im.save(b, "WEBP", quality=calidad, method=6)
    return f"data:image/{tipo};base64," + base64.b64encode(b.getvalue()).decode()


foto = Image.open("blancanieves_cachetes_suaves.png").convert("RGB").resize((1400, 1400), Image.LANCZOS)
ramo = Image.open("rosas_ramo.png").convert("RGBA").resize((900, 800), Image.LANCZOS)

t = open("zoe_plantilla.html", encoding="utf8").read()
t = t.replace("__FOTO__", en_linea(foto))
t = t.replace("__ROSAS__", en_linea(ramo, calidad=82))

open("invitacion_zoe.html", "w", encoding="utf8", newline="\n").write(t)
# Vercel abre index.html como pagina principal
open("publicar/index.html", "w", encoding="utf8", newline="\n").write(t)
shutil.copyfile("publicar/index.html", "index.html")
print(len(t))
