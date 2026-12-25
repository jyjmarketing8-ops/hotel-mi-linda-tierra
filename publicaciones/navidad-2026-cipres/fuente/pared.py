"""Prolonga hacia arriba la pared verde de img/deluxe-cama.jpg para la pieza 3.
Uso: python3 pared.py [carpeta_de_recortes]  ->  escribe pared.jpg. Requiere numpy y Pillow."""
import os
import sys
import numpy as np
from PIL import Image

aqui = os.path.dirname(os.path.abspath(__file__))
sal = sys.argv[1] if len(sys.argv) > 1 else os.path.join(aqui, 'stock/recortes')
rng = np.random.default_rng(1)


def abrir(nombre, caja=None):
    f = Image.open(os.path.join(aqui, '../../../img', nombre)).convert('RGB')
    if caja:
        f = f.crop((caja[0], 0, caja[1], f.height))
    return np.asarray(f.resize((1080, round(f.height * 1080 / f.width)), Image.LANCZOS)).astype(float)


def guardar(a, nombre):
    a = a + rng.normal(0, 1.5, a.shape[:2] + (1,))        # grano mínimo: evita franjas al comprimir
    Image.fromarray(np.clip(a, 0, 255).astype('uint8')).save(os.path.join(sal, nombre), quality=93)


def suave(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


# --- pieza 3: la pared verde sigue hacia arriba (1080x1920) ---
X0, X1, CABLE = 536, 1308, 822                             # recorte: solo la pared, la lámpara y la cama
img = abrir('deluxe-cama.jpg', (X0, X1))
alto = len(img)
x = np.arange(1080)
c = (CABLE - X0) * 1080 / (X1 - X0)
fila = img[4:26].mean(0)
ok = np.abs(x - c) > 14                                    # se deja por fuera el cable
curva = np.stack([np.polyval(np.polyfit(x[ok] / 1080, fila[ok, i], 5), x / 1080) for i in range(3)], 1)
arriba = 1920 - alto
lienzo = np.zeros((1920, 1080, 3))
lienzo[:arriba] = curva[None] * np.linspace(.86, 1, arriba)[:, None, None]
m = suave(np.arange(alto) / 200)[:, None, None]
lienzo[arriba:] = curva[None] * (1 - m) + img * m
fin = arriba + 228
a = np.clip(2.2 - np.abs(x - c + 1.2), 0, 1)[None, :, None]
lienzo[:fin] = lienzo[:fin] * (1 - a) + np.array([28, 30, 22.]) * a
guardar(lienzo, 'pared.jpg')
