"""Genera las esferas de mosaico (inspiradas en la lámpara de las habitaciones Deluxe).
Uso: python3 esferas.py   ->   escribe esfera-<color>.png en esta carpeta. Requiere numpy y Pillow."""
import numpy as np
from PIL import Image, ImageFilter

W, H, R, CX, CY = 1000, 1240, 440, 500, 760      # lienzo de trabajo; la esfera mide 880 px

# (tonos de vidrio, de oscuro a claro) + color de la luz interior
TONOS = {
    'ambar':     ([(120, 52, 8), (176, 84, 14), (222, 130, 28), (246, 176, 62), (255, 206, 110)], (255, 236, 178)),
    'terracota': ([(96, 34, 10), (142, 58, 18), (181, 101, 29), (206, 104, 48), (232, 142, 84)], (255, 214, 160)),
    'salvia':    ([(74, 92, 40), (112, 130, 56), (150, 164, 78), (184, 192, 112), (214, 220, 150)], (250, 250, 206)),
    'oliva':     ([(34, 48, 22), (52, 72, 34), (80, 104, 56), (104, 130, 72), (138, 160, 92)], (232, 240, 176)),
}

def puntos(n, rng):
    """Puntos repartidos en la esfera con algo de desorden, como vidrio cortado a mano."""
    i = np.arange(n) + .5
    phi, th = np.arccos(1 - 2 * i / n), np.pi * (1 + 5 ** .5) * i
    p = np.stack([np.cos(th) * np.sin(phi), np.cos(phi), np.sin(th) * np.sin(phi)], 1)
    p += rng.normal(0, .075, p.shape)
    return p / np.linalg.norm(p, axis=1, keepdims=True)

def esfera(nombre, semilla, n=360):
    rng = np.random.default_rng(semilla)
    tonos, luz = TONOS[nombre]
    tonos, luz = np.array(tonos, float), np.array(luz, float)
    y, x = np.mgrid[0:H, 0:W].astype(float)
    nx, ny = (x - CX) / R, (y - CY) / R
    r2 = nx ** 2 + ny ** 2
    dentro = r2 <= 1
    nz = np.sqrt(np.clip(1 - r2, 0, 1))
    N = np.stack([nx[dentro], ny[dentro], nz[dentro]], 1)
    P = puntos(n, rng)
    d = np.empty((len(N), 2)); idx = np.empty(len(N), int)
    for k in range(0, len(N), 40000):
        c = N[k:k + 40000] @ P.T
        o = np.argpartition(-c, 1, axis=1)[:, :2]
        v = np.take_along_axis(c, o, 1)
        s = np.argsort(-v, axis=1); o = np.take_along_axis(o, s, 1); v = np.take_along_axis(v, s, 1)
        idx[k:k + 40000] = o[:, 0]
        sep = np.linalg.norm(P[o[:, 0]] - P[o[:, 1]], axis=1)
        d[k:k + 40000, 0] = (v[:, 0] - v[:, 1]) / np.maximum(sep, 1e-6)   # distancia a la junta
    junta = np.clip((d[:, 0] - .010) / .010, 0, 1)
    base = tonos[rng.choice(len(tonos), n, p=[.12, .2, .28, .25, .15])][idx]
    base *= (1 + rng.normal(0, .08, n))[idx][:, None]
    # luz de bombillo dentro de la esfera, un poco arriba del centro
    g = np.exp(-((N[:, 0]) ** 2 + (N[:, 1] + .06) ** 2) / .15)
    col = base * (.50 + .62 * N[:, 2])[:, None]
    col = col + (luz - col) * (g * .96)[:, None]
    plomo = np.array([26, 20, 12.]) + g[:, None] * np.array([120, 74, 22.])
    col = plomo + (col - plomo) * junta[:, None]
    # reflejo suave de ventana arriba a la izquierda
    refl = np.exp(-(((N[:, 0] + .46) / .16) ** 2 + ((N[:, 1] + .52) / .10) ** 2))
    col = col + (255 - col) * (refl * .38)[:, None]
    img = np.zeros((H, W, 4)); img[dentro, :3] = np.clip(col, 0, 255)
    img[..., 3] = np.clip((1 - np.sqrt(r2)) * R + .5, 0, 1) * 255
    im = Image.fromarray(img.astype('uint8'), 'RGBA')
    # tapa negra: cubre el casquete de la esfera y sube en curva hasta el cable, como la lámpara real
    neg = np.array([24, 21, 17.])
    yy = (y - (CY - R)) / R                                   # 0 = polo de la esfera
    casquete = dentro & (ny < -.74 + .05 * nx ** 2)
    ancho = np.where(yy < .26, R * (.05 + .62 * np.clip((yy + .22) / .48, 0, 1) ** 1.7), 0)
    cuello = (np.abs(x - CX) < ancho) & (yy > -.22) & (yy <= .26)
    disco = (yy <= -.20) & (yy > -.30) & (np.abs(x - CX) < R * (.05 + .13 * np.clip((-.20 - yy) / .10, 0, 1)))
    cable = (np.abs(x - CX) < 5) & (yy <= -.28)
    m = (casquete | cuello | disco | cable).astype('uint8') * 255
    m = Image.fromarray(m, 'L').filter(ImageFilter.GaussianBlur(1.3))
    luzt = np.clip(1 - np.hypot((x - CX + 90) / 70, (y - (CY - R) - 62) / 26), 0, 1)[..., None] * 58   # brillo del metal
    t = Image.fromarray(np.clip(neg + luzt, 0, 255).astype('uint8'), 'RGB')
    im.alpha_composite(Image.merge('RGBA', (*t.split(), m)))
    im.resize((W // 2, H // 2), Image.LANCZOS).save(f'esfera-{nombre}.png', optimize=True)

def huella(nombre='terracota', semilla=5, n=330):
    """Almohadilla central de la huella, en el mismo vidrio."""
    rng = np.random.default_rng(semilla)
    tonos, luz = (np.array(v, float) for v in TONOS[nombre])
    w, h = 1200, 1000
    y, x = np.mgrid[0:h, 0:w].astype(float)
    campo = sum(a * np.exp(-(((x - cx) / sx) ** 2 + ((y - cy) / sy) ** 2)) for cx, cy, sx, sy, a in
                [(600, 400, 250, 220, 1.0), (330, 640, 165, 150, .84), (870, 640, 165, 150, .84), (600, 690, 170, 150, .62), (600, 560, 330, 150, .42)])
    m = np.clip((campo - .52) * 160, 0, 1)
    paso = int((w * h / n) ** .5)
    gx, gy = np.meshgrid(np.arange(-paso, w + paso, paso), np.arange(-paso, h + paso, paso))
    P = np.stack([gx.ravel(), gy.ravel()], 1).astype(float) + rng.uniform(-.42, .42, (gx.size, 2)) * paso
    P[:, 0] += np.tile([0, paso / 2], len(P) // 2 + 1)[:len(P)]
    D = np.stack([(x - a) ** 2 + (y - b) ** 2 for a, b in P]).astype('float32')
    o = np.argpartition(D, 1, axis=0)[:2]; v = np.take_along_axis(D, o, 0)
    s = np.argsort(v, axis=0); o = np.take_along_axis(o, s, 0); v = np.take_along_axis(v, s, 0)
    junta = np.clip(((v[1] - v[0]) / (2 * np.linalg.norm(P[o[0]] - P[o[1]], axis=2)) - 2.9) / 2.4, 0, 1)
    junta *= np.clip((campo - .545) * 60, 0, 1)
    vol = np.clip((campo - .5) / .75, 0, 1) ** .5
    col = tonos[rng.choice(len(tonos), len(P), p=[.12, .2, .28, .25, .15])][o[0]] * (.55 + .55 * vol)[..., None]
    g = np.exp(-(((x - 600) / 230) ** 2 + ((y - 520) / 180) ** 2))
    col += (luz - col) * (g * .92)[..., None]
    plomo = np.array([26, 20, 12.]) + g[..., None] * np.array([120, 74, 22.])
    col = plomo + (col - plomo) * junta[..., None]
    img = np.dstack([np.clip(col, 0, 255), m * 255]).astype('uint8')
    im = Image.fromarray(img, 'RGBA'); im = im.crop(im.getchannel('A').point(lambda v: 255 * (v > 8)).getbbox())
    im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.LANCZOS).save('huella.png', optimize=True)

if __name__ == '__main__':
    for k, nombre in enumerate(TONOS):
        esfera(nombre, 11 + k)
    huella()
