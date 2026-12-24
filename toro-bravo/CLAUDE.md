# Restaurante Toro Bravo — sitio web

Sitio estático (un solo `index.html` con CSS y JS integrados, sin dependencias ni build) de Toro Bravo, Ciudad Quesada, San Carlos. Marca independiente del Hotel Mi Linda Tierra (el restaurante está dentro del hotel). Listo para moverse a su propio repositorio y dominio.

## Posicionamiento
"La casa de la carne en San Carlos". Se demuestra con pruebas (cortes, proceso, reseñas reales), no con rankings ("el #1") que no podamos respaldar.

## Marca
- Verde monte `#0C1C17` (fondo), verde `#0F2A22` (bandas), crema `#F3ECDD` (texto), latón `#C9B67E` (precios y detalles).
- Rojo Toro `#E0401C` para acentos; botones en `#C2361A` (contraste AA con texto blanco).
- Tipografía: Playfair Display solo en titulares grandes + DM Sans (sin serifa) para la carta, precios y texto, por legibilidad.
- Voseo costarricense en la web ("Reservá tu mesa"). Las descripciones de la carta se copian tal cual del menú.

## Datos editables (en el `<script>` al final)
- `CONFIG.whatsapp` — `50689803030` (8980 3030), WhatsApp de reservas.
- `CONFIG.horario` — **Pendiente:** horario real. La hora de la reserva es libre (campo de hora) hasta tener el horario.
- `CONFIG.reservasEndpoint` — opcional: URL que recibe la reserva en JSON (Supabase, Formspree, Google Apps Script). Vacío = la reserva se envía y confirma por WhatsApp.
- `CONFIG.redes`, `CONFIG.mapa`, `CONFIG.hotel`.
- `MENU` — la carta (fuente: Menú de Cartilla). `cut:1` la muestra en "Cortes del Toro"; `star:1` es el corte insignia.
- `FOTOS` — foto por plato en `img/platos/` (clave = nombre exacto del plato; también `Bebidas` para la foto de encabezado). Los 5 cortes salen grandes (1600×1200); el resto, como miniatura cuadrada en la carta (480×480). `ref:1` = foto referencial (muestra el aviso); `cr` = créditos de la foto; `v` = video en `video/` (botón "Ver video" sobre la foto, solo en los cortes destacados) y `vd` = duración que muestra el botón.
- Fotos propias: Gallón Sancarleño (Instagram @torobravoresta, publicación "A la parrilla para compartir") y Toro Bravo Black (cuadro del segundo 18,6 del video del chef, sin textos encima).
- `video/toro-bravo-black.mp4` — video del chef presentando la hamburguesa (1 min, 960×720, H.264 + AAC, ~12,6 MB, `faststart`). Se descarga solo al tocar play. Original: 4K 4:3 de 330 MB, no se sube al repo.
- Las otras 15 fotos de platos son **referenciales**: fotos libres de Wikimedia Commons (CC0, CC BY, CC BY-SA), recortadas y con ajuste de color. Autores y licencias en `img/platos/CREDITOS.md`.
- `CONFIG.creditos` — `true`: el sitio está publicado y las licencias CC BY / CC BY-SA exigen dar crédito. Solo se puede poner en `false` cuando no quede ninguna foto referencial.
- `CONFIG.hotel` — vacío mientras el sitio del hotel no esté publicado (el nombre del hotel sale sin enlace).
- `GALERIA` — fotos reales en `img/galeria/` para la sección "Desde nuestra cocina" (`f` archivo, `t` pie de foto, `a` descripción). Vacío = la sección no se muestra. Si se conoce el plato exacto, ponelo también en `FOTOS`. Hoy tiene: medallón de lomito Prime, róbalo a la huancaína, el risotto y un medallón con vino (de Instagram, 1000×1250; no están en la carta, por eso van aquí y sin precio), y dos fotos de entradas servidas en un evento, reencuadradas a 4:5 y editadas.
- `REVIEWS` — solo reseñas reales con permiso; vacío = la sección no se muestra.

## Términos de la carne
En Costa Rica el término más crudo se dice **azul** (no "rojo"). La guía muestra: Azul, Término medio, Tres cuartos, Bien cocido.

## Reglas
- No inventar precios, horarios, reseñas ni datos.
- 44 px mínimos en botones y campos; inputs a 16 px o más.
- Imágenes JPG, máx. 1600 px de ancho, calidad ~80.

## Publicación
- Publicado en **https://restaurantorobravo.vercel.app** (enlace de la bio de Instagram).
- Vive en el proyecto de Vercel `hotel-mi-linda-tierra` (el token no puede crear proyectos nuevos). El dominio `restaurantorobravo.vercel.app` está asignado a la rama `claude/sleepy-cannon-lncpvf`: cada push a esa rama lo actualiza. `vercel.json` (raíz del repo) redirige `/` de ese dominio a `/toro-bravo/`. El hotel sigue en `hotel-mi-linda-tierra.vercel.app` desde `main`.
- Si la rama se fusiona a `main`, cambiá en Vercel → Settings → Domains la rama del dominio a `main`.

## Pendientes
- Logo de Toro Bravo en PNG/SVG (hoy se usa una marca tipográfica).
- Fotos reales de platos para reemplazar las referenciales (mismo nombre de archivo en `img/platos/`; quitar `ref` y `cr` en `FOTOS`). La vista pública de Instagram (`instagram.com/torobravoresta/embed/`) solo trae las 6 publicaciones más recientes; las más viejas hay que bajarlas desde la cuenta. Alternativa: generarlas en ChatGPT Plus con `img/platos/PROMPTS-IA.md`.
- Horario, TikTok (si hay), enlace exacto de Google Maps y dominio.
