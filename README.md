
# Nuxt Laptops Site

## Cómo ejecutar
1. Asegúrate de tener Node 18+.
2. En una terminal, ve a esta carpeta y ejecuta:
   ```bash
   npm install
   npm run dev
   ```
3. Abre `http://localhost:3000`.

Este proyecto usa **@nuxt/content** para leer los archivos Markdown ubicados en `content/laptops/*.md`, generados automáticamente desde `Laptops.csv`.

## Estructura de navegación
- **/brand** → índice por marca → `/brand/DELL`, etc.
- **/os** → índice por sistema operativo → `/os/Windows 11`, etc.
- **/screen** → índice por tamaño (cm) → `/screen/39.6`, etc.
- **/processor** → índice por procesador → `/processor/Intel Core i7`, etc.
- Documentos individuales de equipo: `/laptops/<slug>` (por ejemplo, `/laptops/dell-xps-13`).

## Regenerar Markdown desde CSV
Puedes usar `scripts_generate_markdown.py` como referencia para volver a generar los `.md` a partir del CSV.
