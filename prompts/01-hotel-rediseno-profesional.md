# Prompt 1 — Rediseño profesional del sitio del Hotel Mi Linda Tierra

> Cómo usarlo: abrí este repo en Claude Code y pegá todo lo que está debajo de la línea.
> Antes, completá lo que puedas del bloque **Datos que aporta el hotel** (lo que quede vacío, Claude lo deja marcado como pendiente en vez de inventarlo).

---

Quiero llevar el sitio del **Hotel Mi Linda Tierra** (Ciudad Quesada, San Carlos, Costa Rica) a un nivel de diseño profesional, comparable con un hotel boutique bien hecho, sin perder la calidez sancarleña. Trabajá sobre el `index.html` actual de este repo y respetá todo lo que dice `CLAUDE.md` (marca, estructura, datos editables, reglas y pendientes).

## Objetivo
1. Que en los primeros 5 segundos en el celular se entienda: qué es el hotel, dónde está, por qué quedarse aquí y cómo reservar.
2. Subir las reservas directas (WhatsApp, Booking, Expedia) y las consultas de eventos en Platanar.
3. Verse claramente más profesional: jerarquía tipográfica, ritmo de espaciado, fotos bien tratadas, microinteracciones discretas.

## Usá estas skills, en este orden
1. **`superpowers:brainstorming`** — Antes de tocar código, haceme como máximo 5 preguntas clave (público principal, qué vender primero, tono de fotos, qué secciones sobran o faltan). Después resumí el plan en una lista corta y esperá mi visto bueno.
2. **`website-design:web-design-system`** — Proponé 2 direcciones de diseño basadas en sitios reales de hoteles boutique y eco-lodges, ambas dentro del Libro de Marca (oliva `#506838`, salvia `#B8C070`, terracota `#B5651D`, crema `#F6F1E6`, Poppins). Mostrame las dos y yo elijo.
3. **`design-skills:design-elevation`** + **`frontend-design:frontend-design`** — Implementá la dirección elegida en `index.html`: tokens de color y tipografía en `:root` (manteniendo `light-dark()`), escala tipográfica, retícula, tarjetas de habitaciones, galería y formulario de reserva del héroe.
4. **`design-skills:ux-writing`** — Revisá todos los textos: voseo costarricense ("Reservá", "Escribinos"), botones con verbos claros, mensajes de WhatsApp precargados (`data-wa`) cortos y útiles.
5. **`small-business:seo-ai-visibility`** — Resolvé el pendiente de SEO: `<title>`, meta description, Open Graph, `schema.org/Hotel` (con `containsPlace` o `department` hacia Toro Bravo y Platanar) y que el sitio se entienda bien en buscadores y asistentes de IA. Sin inventar calificaciones ni precios.
6. **`design-skills:accessibility-audit`** — WCAG 2.1 AA: contraste en claro y oscuro, foco visible, textos alternativos, botones de 44 px, inputs de 16 px.
7. **`website-design:web-review`** — Hacé una crítica honesta del resultado como si fueras un cliente que compara con otros hoteles de San Carlos; corregí lo que salga.
8. **`run`** — Abrí la página y sacá capturas a 390 px y 1440 px, en modo claro y oscuro. Mostrámelas.
9. **`superpowers:verification-before-completion`** — No me digas que está listo sin haber revisado capturas, consola sin errores, enlaces de WhatsApp/Booking/Expedia y menú lateral funcionando.
10. **`vercel:deploy`** — Solo si te lo pido: publicá una vista previa para compartir.

## Cambio importante: Toro Bravo pasa a ser marca propia
El restaurante va a tener su propio sitio (ver `prompts/02-toro-bravo-sitio-propio.md`). En el sitio del hotel:
- Mantené la sección `#toro`, pero como **vitrina de una marca aliada**: su propio rojo `#E0401C` sobre fondo oscuro, con el logo/rótulo de Toro Bravo, una frase de posicionamiento y un botón **"Conocé Toro Bravo"** que lleve a su sitio (dejá la URL en `CONFIG.toroBravo`, por ahora `#`).
- Mensaje para el huésped: "Dormís aquí y cenás en una de las parrillas de referencia de San Carlos, a pasos de tu habitación" (ajustalo con ux-writing).
- Quitá "Restaurante del hotel" como etiqueta; usá algo como "Restaurante · Dentro del hotel".

## Reglas que no se negocian
- No inventes precios, horarios, reseñas, premios ni cifras. Si falta un dato, dejá un `<!-- PENDIENTE: ... -->` visible en el código y listalo al final.
- Logo: `img/logo_color.png` en fondos claros y `img/logo_white.png` en oscuros; nunca deformarlo, recolorearlo ni recortarlo.
- Un solo `index.html`, sin dependencias ni build. Imágenes nuevas en `img/`, JPG, máximo 1600 px de ancho, calidad ~80.
- Mantené el orden de secciones de `CLAUDE.md` salvo que te apruebe un cambio.
- Rendimiento: imágenes con `loading="lazy"` (menos la del héroe), `width`/`height` declarados, nada de librerías externas salvo Google Fonts.

## Datos que aporta el hotel (completar)
- Enlace exacto de la propiedad en Booking.com: …
- Fotos nuevas (piscinas, jacuzzi, gimnasio, Platanar): …
- Calificaciones reales en Booking / Google / TripAdvisor que se puedan citar, con fecha: …
- Reseñas reales que podamos usar (con nombre o iniciales y permiso): …
- Dominio del hotel: …

## Entrega
1. Resumen de lo que cambió, sección por sección.
2. Capturas 390 px y 1440 px (claro y oscuro).
3. Lista de pendientes que necesitan datos del hotel.
4. Commit en la rama de trabajo con un mensaje claro.
