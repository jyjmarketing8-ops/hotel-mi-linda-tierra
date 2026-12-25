"""Prepara las ramas: quita el fondo blanco de las fotos de Adobe Stock y las guarda con transparencia.
Las fotos originales NO van en el repositorio (la licencia no permite redistribuirlas sueltas).
Descargalas de Adobe Stock (gratuitas) a la carpeta stock/ con estos nombres:
  466528621 -> stock/cipres.jpg    285665194 -> stock/abeto.jpg
  615100566 -> stock/regalo.jpg    534623824 -> stock/perro.jpg
La pared de la pieza 3 sale de pared.py
Uso: python3 recortar.py [carpeta_stock]   Requiere numpy y Pillow."""
import os
import sys
import numpy as np
from PIL import Image, ImageFilter

aqui = os.path.dirname(os.path.abspath(__file__))
stock = sys.argv[1] if len(sys.argv) > 1 else os.path.join(aqui, 'stock')
sal = os.path.join(stock, 'recortes')
os.makedirs(sal, exist_ok=True)


def fondo(a):
    """Estima la iluminación del fondo blanco con una superficie suave."""
    h, w = a.shape[:2]
    y, x = np.mgrid[0:h:12, 0:w:12]
    m = a[::12, ::12]
    X, Y = x / w, y / h
    B = np.stack([np.ones_like(X), X, Y, X * Y, X**2, Y**2, X**3, Y**3], -1)
    claro = (m.min(-1) > np.percentile(m.min(-1), 45)) & (m.max(-1) - m.min(-1) < 26)
    yy, xx = np.mgrid[0:h, 0:w]
    XX, YY = xx / w, yy / h
    BB = np.stack([np.ones_like(XX), XX, YY, XX * YY, XX**2, YY**2, XX**3, YY**3], -1)
    return np.stack([BB @ np.linalg.lstsq(B[claro], m[claro][:, i], rcond=None)[0] for i in range(3)], -1)


def recortar(nombre, caja, salida, lados, umbral=.075):
    """lados: bordes que se difuminan (i, d, a, b) porque no tocan el borde de la pieza."""
    a = np.asarray(Image.open(os.path.join(stock, nombre)).convert('RGB')).astype(float)
    r = np.clip(a / np.maximum(fondo(a), 1), 0, 1)
    x0, y0, x1, y1 = caja
    r = r[y0:y1, x0:x1]
    alfa = np.clip((1 - r.min(-1) - umbral) / (.545 - umbral), 0, 1)
    h, w = alfa.shape
    dx, dy = np.arange(w) / 46, np.arange(h) / 46
    for l, v in (('i', dx[None]), ('d', dx[::-1][None]), ('a', dy[:, None]), ('b', dy[::-1][:, None])):
        if l in lados:
            alfa = np.where(alfa < .45, alfa * np.clip(v, 0, 1), alfa * np.clip(v * 8, 0, 1))
    color = np.clip((r - (1 - alfa[..., None])) / np.maximum(alfa[..., None], 1e-3), 0, 1)
    im = Image.fromarray((np.dstack([color, alfa]) * 255).astype('uint8'), 'RGBA')
    im.save(os.path.join(sal, salida))
    print(salida, im.size)


recortar('cipres.jpg', (1730, 0, 2356, 760), 'esquina-arriba.png', 'ib')
recortar('cipres.jpg', (0, 830, 905, 1571), 'esquina-abajo.png', 'da')
recortar('cipres.jpg', (900, 1265, 1350, 1545), 'ramita.png', 'idab', .13)
recortar('abeto.jpg', (0, 0, 2400, 720), 'abeto.png', 'b', .16)

# regalo: tono un poco más cálido y fondo prolongado hacia abajo para dar espacio al texto
g = np.asarray(Image.open(os.path.join(stock, 'regalo.jpg')).convert('RGB').resize((1885, 1257), Image.LANCZOS)).astype(float)
g = np.pad(g[:, :1080], ((0, 1350 - 1257), (0, 0), (0, 0)), mode='reflect')
# quita una mancha del concreto: color de alrededor + textura de otra zona
x0, x1, y0, y1 = 850, 1040, 975, 1160
t = np.linspace(0, 1, x1 - x0)[None, :, None]
izq, der = g[y0:y1, x0 - 22:x0].mean((0, 1)), g[y0:y1, x1:x1 + 22].mean((0, 1))
muestra = g[20:20 + y1 - y0, 700:700 + x1 - x0]
borroso = np.asarray(Image.fromarray(muestra.astype('uint8')).filter(ImageFilter.GaussianBlur(14))).astype(float)
parche = izq * (1 - t) + der * t + (muestra - borroso)
yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0]
m = np.clip(np.minimum.reduce([xx, x1 - x0 - 1 - xx, yy, y1 - y0 - 1 - yy]) / 45, 0, 1)[..., None]
g[y0:y1, x0:x1] = g[y0:y1, x0:x1] * (1 - m) + parche * m
g = np.clip(g * np.array([1.075, 1.04, .985]), 0, 255)
Image.fromarray(g.astype('uint8')).save(os.path.join(sal, 'regalo-alto.jpg'), quality=94)
Image.open(os.path.join(stock, 'perro.jpg')).convert('RGB').save(os.path.join(sal, 'perro.jpg'), quality=94)
