"""Pinta una rosa roja con hojas para armar la corona del boceto."""
import random

from pintar_rosas import hoja, lienzo, rosa

random.seed(11)
cuerpo = "".join([
    hoja(190, 110, 130, -38),
    hoja(205, 200, 130, 32),
    hoja(120, 215, 120, 128),
    rosa(165, 165, 112, 25, "r"),
])
open("rosa_sola.svg", "w", encoding="utf8").write(lienzo(340, 340, cuerpo))
