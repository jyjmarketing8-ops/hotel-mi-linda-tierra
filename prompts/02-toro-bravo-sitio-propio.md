# Prompt 2 — Sitio propio del Restaurante Toro Bravo

> Cómo usarlo: abrí Claude Code en este repo (o en un repo nuevo `toro-bravo`) y pegá todo lo que está debajo de la línea.
> Mientras más datos reales completés en **Datos que aporta el restaurante**, mejor va a quedar. Lo que falte, Claude lo deja marcado como pendiente.

---

Vamos a crear el sitio web propio del **Restaurante Toro Bravo**, en Ciudad Quesada, San Carlos, Costa Rica. Hasta ahora era "el restaurante del hotel Mi Linda Tierra"; desde hoy es una **marca independiente**. La meta de negocio es posicionarlo como **el lugar de referencia para comer carne en San Carlos**: el primer nombre que se le viene a alguien cuando piensa en un buen corte en la zona.

## Contexto de marca
- Nombre: Toro Bravo. Nació en 2025, inspirado en la tradición ganadera de San Carlos (la región ganadera más importante del país).
- Identidad visual: rojo Toro Bravo `#E0401C` sobre fondo oscuro (casi negro cálido, tipo `#16130f`), texto crema. Fotos: `img/toro-bravo-entrada.jpg`, `img/toro-bravo-rotulo.jpg`.
- Personalidad: carácter, fuego, oficio y orgullo ganadero. Seguro pero no arrogante; cercano, sancarleño, con voseo ("Reservá tu mesa", "Escribinos").
- Relación con el hotel: discreta. Una línea en el pie y en "Ubicación" ("Dentro del Hotel Mi Linda Tierra, Ciudad Quesada") y nada más. El protagonista es el restaurante.

## Usá estas skills, en este orden
1. **`superpowers:brainstorming`** — Haceme como máximo 6 preguntas para definir: cliente ideal (familias sancarleñas, ganaderos y empresas, turistas, huéspedes), plato o corte insignia, qué hace diferente a nuestra carne (origen, maduración, tipo de parrilla, leña/carbón), ticket promedio y ocasiones de consumo. Resumí el posicionamiento en una frase y esperá mi visto bueno.
2. **`marketing:competitive-brief`** — Investigá los restaurantes de carnes y steakhouses de Ciudad Quesada y San Carlos (Google Maps, TripAdvisor, redes). Decime qué prometen, cómo se ven sus sitios y qué hueco dejan libre que Toro Bravo pueda ocupar. Con eso afinamos el mensaje.
3. **`small-business:brand-style`** — Armá la guía corta de marca de Toro Bravo: paleta completa a partir de `#E0401C` y el fondo oscuro (con contrastes AA verificados), pareja tipográfica (una display con carácter para títulos + Poppins o similar para texto), tratamiento de fotos (cálido, contraste alto, humo y fuego) y tono de voz con ejemplos.
4. **`website-design:web-design-system`** — Proponé 2 direcciones visuales basadas en sitios reales de steakhouses y parrillas premium. Yo elijo una.
5. **`website-design:landing-page`** + **`frontend-design:frontend-design`** — Construí el sitio.
6. **`design-skills:ux-writing`** — Escribí todos los textos: titulares con fuerza, descripciones de cortes que den hambre, botones claros, mensajes de WhatsApp precargados.
7. **`small-business:seo-ai-visibility`** — SEO local fuerte: `schema.org/Restaurant` (`servesCuisine: "Steakhouse"`, `hasMenu`, `openingHoursSpecification`, `address`, `geo`, `priceRange` solo si lo confirmamos), Open Graph para compartir por WhatsApp, y palabras clave como "restaurante de carnes en Ciudad Quesada", "steakhouse San Carlos", "parrilla San Carlos", "dónde comer carne en San Carlos". Incluí una lista de acciones para el **Perfil de Empresa de Google** (categoría, fotos, horario, reseñas) porque ahí se gana la búsqueda local.
8. **`small-business:review-reputation`** — Revisá lo que dicen hoy de Toro Bravo en Google y redes y armá un plan para conseguir más reseñas reales. Las reseñas y la calificación son la prueba de que somos los mejores.
9. **`design-skills:accessibility-audit`** — WCAG 2.1 AA, con atención especial al contraste del rojo sobre oscuro.
10. **`website-design:web-review`** — Crítica honesta comparando con los competidores del paso 2; corregí lo que salga.
11. **`run`** — Capturas a 390 px y 1440 px. Mostrámelas.
12. **`superpowers:verification-before-completion`** — Nada de "listo" sin capturas revisadas, consola limpia y todos los enlaces de WhatsApp, mapa y teléfono probados.
13. **`vercel:deploy`** — Solo si te lo pido, para tener una vista previa o publicarlo en su dominio.
14. *(Opcional, después del lanzamiento)* **`marketing:campaign-plan`** y **`small-business:social-content-engine`** — plan de lanzamiento de la marca y contenido para redes.

## Estructura del sitio (una sola página, móvil primero)
1. **Héroe** a pantalla completa: foto de fuego/corte, frase de posicionamiento, botones **"Reservá tu mesa"** (WhatsApp) y **"Ver el menú"**.
2. **Manifiesto**: la tradición ganadera sancarleña, de dónde viene nuestra carne y cómo la trabajamos (solo hechos que confirmemos).
3. **Cortes de la casa**: 4 a 6 tarjetas grandes con foto, nombre del corte, gramaje y término recomendado. Precio solo si lo damos.
4. **Menú completo**: con pestañas o filtros por categoría (Cortes, Para compartir, Acompañamientos, Platos fuertes, Postres, Bebidas). Datos en un arreglo `MENU` editable al final del archivo.
5. **La parrilla**: el proceso (selección, maduración, fuego, punto) en 3–4 pasos visuales.
6. **Ocasiones**: cena en familia, almuerzo de negocios, celebraciones y grupos, **catering para eventos** (con enlace a Platanar Salón & Eventos).
7. **Lo que dicen nuestros clientes**: solo reseñas reales, con fuente y fecha. Si todavía no hay, dejá la sección preparada y oculta.
8. **Galería** de platos y ambiente.
9. **Horario, ubicación y contacto**: mapa, cómo llegar, teléfono, WhatsApp, redes.
10. **Pie**: logo, horario, redes y "Dentro del Hotel Mi Linda Tierra · Ciudad Quesada".
11. **Botón flotante de WhatsApp** con mensaje "Hola, quisiera reservar una mesa en Toro Bravo para ___ personas el día ___".

## Cómo decir que somos los mejores sin inventar nada
- El posicionamiento se construye con **pruebas**, no con adjetivos: origen de la carne, proceso, oficio del parrillero, calificaciones y reseñas reales.
- Usá frases de marca con carácter ("La casa de la carne en San Carlos", "Carne sancarleña, fuego y oficio") en lugar de rankings que no podamos respaldar ("el #1", "el mejor según…").
- Cualquier cifra o comparación (calificación, premios, años de experiencia del parrillero) solo con fuente. Evitamos publicidad engañosa.

## Reglas técnicas
- Sitio estático igual que el del hotel: `index.html` con CSS y JS integrados, sin dependencias ni build. Ponelo en la carpeta `toro-bravo/` (con sus propias `img/` y un `CLAUDE.md` propio con marca, estructura y reglas), listo para moverlo a su propio repositorio y dominio.
- Datos editables en un `CONFIG` al final: `whatsapp`, `telefono`, `instagram`, `facebook`, `mapa`, `horario`.
- Botones y campos de 44 px mínimo; inputs a 16 px.
- Imágenes JPG en máximo 1600 px de ancho, calidad ~80, `loading="lazy"` menos la del héroe.
- Modo oscuro por defecto (es la identidad de la marca); no hace falta modo claro.
- No inventar precios, horarios, reseñas, premios ni datos. Lo que falte va como `<!-- PENDIENTE: ... -->` y en la lista final.

## Datos que aporta el restaurante (completar)
- WhatsApp y teléfono de reservas de Toro Bravo (¿el mismo del hotel, 8521 2626, u otro?): …
- Horario de atención: …
- Menú con precios (foto o PDF sirve): …
- Corte o plato insignia: …
- Origen de la carne, tipo de maduración, parrilla (leña, carbón, gas): …
- Nombre e historia del parrillero o chef (si quiere aparecer): …
- Fotos de platos, cortes, parrilla y ambiente (mientras más, mejor): …
- Logo de Toro Bravo en buena calidad (PNG o SVG): …
- Instagram, Facebook, TikTok, enlace de Google Maps: …
- Calificación actual en Google / TripAdvisor y reseñas que podamos citar: …
- Dominio deseado (por ejemplo `torobravo.cr` o `torobravosancarlos.com`): …

## Entrega
1. La frase de posicionamiento y el resumen de la guía de marca.
2. El resumen de competencia y qué hueco ocupamos.
3. El sitio en `toro-bravo/` con capturas a 390 px y 1440 px.
4. Plan de acciones para el Perfil de Empresa de Google y para reseñas.
5. Lista de pendientes que necesitan datos del restaurante.
6. Commit en la rama de trabajo con un mensaje claro.
