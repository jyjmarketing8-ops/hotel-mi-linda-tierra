# Hotel Mi Linda Tierra — sitio web

Sitio estático (un solo `index.html` con CSS y JS integrados, sin dependencias ni build) del Hotel Mi Linda Tierra, Ciudad Quesada, San Carlos, Costa Rica.

## Cómo trabajar en este repo
- Abrí `index.html` directo en el navegador para ver los cambios. No hay `npm install` ni compilación.
- Probá siempre en celular (390 px de ancho) y en computadora: la mayoría de visitas son desde el teléfono.
- Las imágenes van en `img/` en JPG (máx. 1600 px de ancho, calidad ~80). No subir fotos originales pesadas.
- Textos en español de Costa Rica, con voseo ("Reservá", "Escribinos").

## Marca (Libro de Marca)
- Verde oliva `#506838` (color principal), salvia `#B8C070` (apoyo), terracota `#B5651D` (acento), crema `#F6F1E6` (fondo).
- Tipografía: Poppins (Google Fonts).
- Logos: `img/logo_color.png` para fondos claros, `img/logo_white.png` para fondos oscuros. Nunca deformar, recolorear ni recortar el logo.
- Tono: cálido, cercano y profesional. Hospitalidad sancarleña, sin exagerar.
- Toro Bravo usa su propio rojo `#E0401C` sobre fondo oscuro. Platanar Salón & Eventos usa negro y dorado.

## Estructura de la página (en orden)
Menú lateral (botón ☰ arriba a la izquierda) · Encabezado · Héroe con formulario de reserva · Cifras · Quiénes somos (`#nosotros`) · Dos edificios · Habitaciones (`#habitaciones`, pestañas Standard/Deluxe/Familiares) · Experiencias (`#experiencias`) · Restaurante Toro Bravo (`#toro`) · Platanar Salón & Eventos (`#platanar`) · Pet Friendly (`#pet`) · Galería (`#galeria`) · Contacto (`#contacto`) · Ubicación (`#ubicacion`) · Pie · Botón flotante de WhatsApp.

## Datos editables
Todo lo configurable está en el `<script>` al final de `index.html`:
- `CONFIG.whatsapp` — `50685212626` (8521 2626).
- `CONFIG.booking` — hoy es una búsqueda por nombre. **Pendiente:** reemplazar por el enlace exacto de la propiedad en Booking.com.
- `CONFIG.expedia` — propiedad `h42693861`.
- `ROOMS`, `AM_A`, `AM_B`, `EXP`, `KIT`, `GAL` — habitaciones, amenidades, experiencias, Kit Patitas Felices y galería.

Los botones con `data-wa="..."` abren WhatsApp con un mensaje ya escrito; los textos están en el manejador de clics de `data-wa`.

## Publicaciones para redes
En `publicaciones/<campaña>/` van los JPG listos para subir, `textos.md` con los textos y `fuente/` con los archivos editables.
- **Estilo pedido por el cliente: minimalista.** Una foto real, una frase corta en Poppins 300 y el logo, todo centrado y con mucho aire. Navidad se nota por una rama de ciprés o abeto real, no por dibujos ni adornos. El teléfono va en el texto, no en la imagen.
- `navidad-2026-cipres` es la serie vigente. `navidad-2026` es la primera propuesta (esferas de mosaico) y el cliente la descartó: no usarla de referencia.
- Las ramas, el regalo y el perro son fotos gratuitas de Adobe Stock. Las originales no se suben porque el repositorio es público y la licencia no permite redistribuirlas; los números están en `fuente/recortar.py`.
- Para cambiar un texto: editá `fuente/publicaciones.html` y corré `recortar.py`, `pared.py` y `exportar.js` en `fuente/` (requiere Playwright y Poppins).
- Medidas: publicación 1080×1350, historia 1080×1920 (dejar libres 250 px arriba y 300 px abajo).

## Reglas
- No inventar precios, horarios, reseñas ni datos que no estén en el Libro de Marca o que no confirme el hotel.
- Mantener 44 px mínimos en botones y campos; inputs a 16 px para que el iPhone no haga zoom.
- Mantener funcionando el modo oscuro (variables `light-dark()` en `:root`).

## Pendientes
- Enlace exacto de Booking.com.
- Fotos de piscinas, jacuzzi, gimnasio y Platanar (agregarlas en `img/` y en `GAL` / secciones).
- Galería de Toro Bravo con más fotos.
- Dominio propio, SEO (meta, Open Graph, schema.org `Hotel`), Google Analytics / Meta Pixel.
- Disponibilidad y precios en vivo: requiere un channel manager o motor de reservas (Cloudbeds, SiteMinder u otro) conectado a Booking y Expedia.
