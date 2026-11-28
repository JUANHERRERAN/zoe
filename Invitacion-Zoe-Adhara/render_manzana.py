"""Renderiza una manzana 3D realista trazando rayos con numpy y la guarda con fondo transparente."""
import math

import numpy as np
from PIL import Image

N = 1800          # se calcula al doble y se reduce para suavizar los bordes
FINAL = 900
EXT = 1.42        # mitad del ancho de la escena

# Giro de la manzana: se inclina hacia la camara para que se vea la cavidad de arriba
INCL, LADEO = math.radians(13), math.radians(-4)
cx, sx = math.cos(INCL), math.sin(INCL)
cz, sz = math.cos(LADEO), math.sin(LADEO)
ROT = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])


def a_manzana(p):
    return p @ ROT


def forma(p):
    """Distancia aproximada a la superficie, con hombros, cavidades y lobulos de la base."""
    q = a_manzana(p)
    x, y, z = q[..., 0], q[..., 1] / 1.02, q[..., 2]
    largo = np.sqrt(x * x + y * y + z * z) + 1e-9
    phi = np.arctan2(np.sqrt(x * x + z * z), y)
    az = np.arctan2(z, x)
    r = 1.0
    r = r - 0.66 * np.exp(-(phi / 0.34) ** 2)
    r = r + 0.075 * np.exp(-((phi - 0.78) / 0.36) ** 2)
    r = r - 0.13 * np.clip((phi - 1.45) / 1.5, 0, 1) ** 1.5
    base = np.exp(-((math.pi - phi) / 0.62) ** 2)
    r = r - 0.2 * np.exp(-((math.pi - phi) / 0.27) ** 2)
    r = r * (1 + 0.024 * np.cos(5 * az + 0.6) * base)
    return largo - r


def normal(p):
    e = 0.0016
    dx = forma(p + [e, 0, 0]) - forma(p - [e, 0, 0])
    dy = forma(p + [0, e, 0]) - forma(p - [0, e, 0])
    dz = forma(p + [0, 0, e]) - forma(p - [0, 0, e])
    n = np.stack([dx, dy, dz], -1)
    return n / (np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9)


def unit(v):
    v = np.array(v, float)
    return v / np.linalg.norm(v)


def suave(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def ventana(R, centro, ancho, alto):
    """Reflejo de un ventanal con cruz, el brillo tipico de una fruta encerada."""
    w = unit(centro)
    u = unit(np.cross([0, 1, 0], w))
    v = np.cross(w, u)
    pu = R @ u
    pv = R @ v
    frente = R @ w
    m = suave(1, .3, (np.abs(pu) / ancho) ** 2 + (np.abs(pv) / alto) ** 2) * (frente > 0)
    cruz = 1
    return m * (0.32 + 0.68 * cruz) * (1.05 - 0.45 * (pv / alto + 1) / 2)


# Trazado de rayos ortografico
ys, xs = np.mgrid[:N, :N]
px = (xs + 0.5) / N * 2 - 1
py = 1 - (ys + 0.5) / N * 2
o = np.stack([px * EXT, py * EXT, np.full_like(px, 2.0, dtype=float)], -1).reshape(-1, 3)
t = np.zeros(len(o))
vivos = np.arange(len(o))
golpe = np.zeros(len(o), bool)
for _ in range(120):
    if len(vivos) == 0:
        break
    p = o[vivos] + np.array([0, 0, -1.0]) * t[vivos, None]
    d = forma(p)
    t[vivos] += d * 0.55
    golpe[vivos[d < 0.0012]] = True
    vivos = vivos[(d >= 0.0012) & (t[vivos] < 4.2)]
print("pixeles", int(golpe.sum()))

idx = np.flatnonzero(golpe)
P = o[idx] + np.array([0, 0, -1.0]) * t[idx, None]
Nn = normal(P)
Q = a_manzana(P)
Q[:, 1] /= 1.02
phi = np.arctan2(np.hypot(Q[:, 0], Q[:, 2]), Q[:, 1])
az = np.arctan2(Q[:, 2], Q[:, 0])

# Piel: rojo sangre con vetas verticales que nacen de la cavidad
rng = np.random.default_rng(6)
veta = np.zeros_like(az)
for k, peso in ((7, .3), (13, .26), (23, .2), (41, .14), (73, .1)):
    veta += peso * np.sin(az * k + rng.uniform(0, 6.3) + np.sin(phi * 3 + k) * 0.8)
veta = veta * 0.5 + 0.5
hondo = np.array([.026, .0007, .0014])
vivo = np.array([.125, .0024, .0050])
albedo = hondo + (vivo - hondo) * (0.26 + 0.74 * veta)[:, None] ** 1.4
# La zona de la cavidad es mas clara y amarillenta, como en una manzana real
cav = np.exp(-(phi / 0.42) ** 2)[:, None]
albedo = albedo * (1 - cav * 0.72) + np.array([.11, .06, .012]) * cav * 0.72

# Pecas naturales de la piel
fi = phi * 19
fa = az * 23 + np.sin(phi * 37) * 2.3
ci, ca = np.floor(fi), np.floor(fa)
semilla = np.sin(ci * 127.1 + ca * 311.7) * 43758.5453
az1 = semilla - np.floor(semilla)
semilla2 = np.sin(ci * 269.5 + ca * 183.3) * 43758.5453
az2 = semilla2 - np.floor(semilla2)
dd = np.hypot((fi - ci - .15 - az1 * .7), (fa - ca - .15 - az2 * .7) * np.clip(np.sin(phi), .3, 1) * 1.2)
peca = suave(0.075, 0.03, dd) * (np.modf(az1 * 7.31)[0] > .5)
albedo = albedo + peca[:, None] * np.array([.2, .1, .07]) * 0.55

V = np.array([0, 0, 1.0])
R = 2 * (Nn @ V)[:, None] * Nn - V

# Luces
llave = unit([-.52, .66, .58])
dif = np.clip((Nn @ llave + .22) / 1.22, 0, 1) ** 1.25
relleno = np.clip((Nn @ unit([.75, -.1, .5]) + .3) / 1.3, 0, 1)
oclus = (1 - .9 * np.exp(-(phi / .5) ** 2)) * (1 - .55 * np.exp(-((math.pi - phi) / .55) ** 2))
col = albedo * (dif[:, None] * 3.6 + relleno[:, None] * .55 + .10) * oclus[:, None]

# Luz que atraviesa la piel en los bordes
borde = (1 - np.clip(Nn @ V, 0, 1))
col += np.array([.13, .004, .008]) * (borde ** 2 * dif)[:, None] * 1.1

# Cera: reflejos
fres = .035 + .965 * borde ** 5
vent = ventana(R, [-.52, .6, .6], .2, .3)
col += vent[:, None] * np.array([1.0, .985, .97]) * .95 * oclus[:, None]
col += (np.clip(R @ unit([-.25, .95, .2]), 0, 1) ** 26)[:, None] * np.array([1, .96, .96]) * .2 * oclus[:, None]
col += (np.clip(R @ unit([.8, -.25, .52]), 0, 1) ** 42)[:, None] * np.array([1, .72, .8]) * .07
col += (fres * np.clip(.55 + R @ unit([0, .3, -.9]) * .45, 0, 1))[:, None] * np.array([.74, .86, 1.0]) * .24 * oclus[:, None]
col += (np.clip(-Nn[:, 1], 0, 1) ** 2)[:, None] * np.array([.32, .05, .07]) * .22

# Revelado fotografico
col = col * 1.08
col = col * (2.51 * col + .03) / (col * (2.43 * col + .59) + .14)
col = np.clip(col, 0, 1) ** (1 / 2.2)

img = np.zeros((N * N, 4), float)
img[idx, :3] = col
img[idx, 3] = 1
# Evita un halo oscuro al reducir: los pixeles vacios toman el rojo oscuro de la piel
img[~golpe, :3] = [.2, .01, .02]
sal = Image.fromarray((img.reshape(N, N, 4) * 255).astype(np.uint8), "RGBA").resize((FINAL, FINAL), Image.LANCZOS)
sal.save("manzana_3d.png")
f = Image.new("RGB", (FINAL, FINAL), (255, 245, 247))
f.paste(sal, (0, 0), sal)
f.save("manzana_prueba.png")
print("listo", sal.getbbox())
