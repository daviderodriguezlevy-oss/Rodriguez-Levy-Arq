# Contexto del proyecto · Casa Ospina Duarte

Este archivo resume todo lo trabajado con Claude, para que una conversación nueva pueda seguir donde quedó. **Claude: lee este archivo completo antes de cambiar nada.**

## El proyecto
- Vivienda unifamiliar de dos pisos en Niza, Bogotá. Año 2026.
- **Arquitecto: Arq. David Rodríguez Levy.** Su nombre debe aparecer en todo: páginas, planos, renders y portadas.
- Familia (usada en la simulación):
  - Andrés, papá, 41 años. Trabaja desde casa, en la oficina del 2.º piso.
  - Laura, mamá, 39 años. Trabaja fuera y sale en carro.
  - Sara, 7 años.
  - Tomás, 12 años.
  - Beatriz, 74 años. Tiene problemas de movilidad; su habitación está en el 1.er piso, todo accesible.

## Dónde vive cada cosa
- Sitio público (GitHub Pages): https://daviderodriguezlevy-oss.github.io/Rodriguez-Levy-Arq/
- Repositorio: `daviderodriguezlevy-oss/Rodriguez-Levy-Arq`, rama `main`. Publicar = hacer push a `main`.
- También hay copias como artefactos de Claude (privados del usuario):

| Artefacto | Slug |
|---|---|
| Sitio completo | b885fe15-4680-4098-bff8-2b9065647b2a |
| Visor de planos | 8d4a9fcd-e848-4a1d-aa0c-00cd74d2fef4 |
| Modelo 3D completo | cf123a56-6112-4185-aa67-88a35241dbb6 |
| Estructura 3D | 809fb4f4-3c33-48ac-b758-fee9c1655f0a |
| Redes 3D | 96ae9f73-4f23-4805-a992-a2a906561778 |

**Regla para cada cambio:** actualizar los archivos, publicar en GitHub (push a `main`) y, si es posible, también el artefacto del sitio.

## Estructura del repositorio
- `index.html`: **portada**. Fondo negro liso (#121212). Arriba a la izquierda, tres burbujas en fila en este orden: Sobre mí → `sobre-mi.html`, Contacto → `contactos.html` y Proyectos → `casa-ospina-duarte.html` (esta última en blanco para resaltar). Abajo a la izquierda, "David Rodríguez" en letra pequeña y "Levy" gigante en Inter Tight 700 (estilo de la referencia Ollef). En la parte central derecha, un edificio abstracto hecho de una nube de puntos 3D que gira sobre su eje y "respira" (`js/edificio.js`, en un canvas). El arquitecto aprobó este diseño el 12/12/2026.
- `sobre-mi.html` y `contactos.html`: páginas internas. Estilo común en `estilo.css`. Sobre mí tiene solo la tabla de datos (el arquitecto pidió quitar el texto y el espacio de la foto).
- Datos: arquitecto de la Pontificia Universidad Javeriana; nació en Bogotá el 21 de enero de 2004. Correo daviderodriguezlevy@gmail.com, teléfono 316 377 7776, Instagram @davidrodriguezlevy.
- `casa-ospina-duarte.html`: página del proyecto Casa Ospina Duarte. **No se edita a mano.** Se genera así: `cat herramientas/head.html herramientas/app.js > casa-ospina-duarte.html`.
  - `head.html` tiene el estilo y el HTML. `app.js` tiene los álbumes (`ALBUMS`), los planos (`PLANS`) y los modelos (`MODS`).
  - Los visores y las portadas llevan `?v=AAAAMMDDhhmm`. Al cambiar algo, sube ese número para que el navegador no use la copia vieja.
- **Video tutorial (30 s):** en la página del proyecto hay un botón "Cómo recorrer la página · 30 s" en la portada y un aviso la primera vez que alguien entra. Ambos están ocultos hasta que exista `img/tutorial.mp4`; la miniatura es `img/tutorial.jpg`. El video se hizo en Claude (animación "Cómo recorrer la Casa Ospina Duarte", slug 08065fa6-e65a-4a16-ab50-f26e351e1926) y se exporta desde allí en MP4.
- `img/`: fotos con marca de agua "— ARQ. DAVID RODRÍGUEZ LEVY" abajo a la derecha (`herramientas/wm.py`). Cada foto tiene su miniatura `_t.jpg` de 720×405. `fondo.jpg` y `frente.webp` son la portada; van sin marca.
- `planos/`: visor de planos en Three.js. Los datos están en `planos.json`: 11 láminas de 50×35 m; `segs`, `texts`, `circ`, `fx`. `herramientas/items.py` sirve para mover o escalar elementos de una lámina.
- `modelo/`: maqueta en acrílico, con la simulación "Un día en la casa" (`dia.json`, generado con `herramientas/sim.py`).
- `estructura/`: estructura 3D (`estructura.json`). Al tocar un elemento, se resaltan en azul todos los de su tipo y aparece una ficha.
- `redes/`: seis sistemas de redes en 3D (`redes.json`).
- `google6691968b7ecf5808.html`: verificación de Google Search Console. **No borrar.**

## Estilo (decisiones del arquitecto)
- Elegante y minimalista, con paleta neutra oscura (fondo #0b0a09, texto #f3ece4). Nada de naranja.
- Tipografía Archivo, ligera. En la portada: "OSPINA" detrás de la casa y "Duarte" en letra script delante.
- Las fotos se muestran con saturación y exposición bajas (`filter: saturate(.62) contrast(.96) brightness(.9)`); la portada también.
- Las capas de los visores son interruptores con una descripción corta debajo.
- El resaltado en la estructura es azul luminoso; lo demás se oscurece.
- Las imágenes nuevas se igualan en color con las existentes (`herramientas/grade.py`).

## Estado y pendientes
- **Google Safe Browsing** marcó el sitio como "engañoso"; probablemente es un falso positivo. Se pidió la revisión en Search Console. Si la rechazan, la alternativa es Cloudflare Pages.
- **Los archivos de AutoCAD (DWG) y SketchUp** no tienen todavía el nombre del arquitecto ni el cambio de pilotes a zapatas; eso solo está en la web.
- **Estructura:** es un predimensionamiento, no un cálculo; debe revisarlo un ingeniero estructural (NSR-10). Se detectaron estos puntos, que el arquitecto decidió dejar así por ahora:
  - una viga en diagonal por una columna corrida 22 cm;
  - cuatro columnas amarradas en una sola dirección;
  - un eje que se quiebra 77 cm.

## Protección del contenido (17/12/2026)
- **Datos cifrados:** los visores ya no leen JSON. Leen `planos/p.txt`, `modelo/m.txt`, `modelo/s.txt` (simulación), `estructura/e.txt` y `redes/r.txt`, que están comprimidos y cifrados. Para editarlos: `python3 herramientas/proteger.py descifrar planos/p.txt planos.json`, editar, y `python3 herramientas/proteger.py cifrar planos.json planos/p.txt 3`. Cada visor los abre con la función `LD()`.
- **Frenos de copiado** (`herramientas/guardia.html`, pegado en la página del proyecto y en los 4 visores): sin clic derecho, sin arrastrar imágenes, sin Ctrl+S, Ctrl+P ni Ctrl+U, y al imprimir solo sale un aviso de derechos de autor.
- **Imágenes:** máximo 1600 px, con marca invisible y metadatos de autor (`herramientas/marca.py`). Para comprobar si una imagen copiada es suya: `python3 herramientas/marca.py verificar foto.jpg` (cerca de 100 % = es suya; una imagen ajena da alrededor de 50 %). Toda imagen nueva debe pasar por `marca.py marcar`.
- **Buscadores:** `noimageindex` en las páginas y el archivo `_headers` para Cloudflare Pages.
- **Pendiente del arquitecto:** pasar el sitio a Cloudflare Pages y volver privado el repositorio.

## Presupuesto completo (17/12/2026)
Hoja de cálculo en Claude: https://claude.ai/artifact/VVWJD8fVbx5ufJByRAgGj3
Pestañas: Resumen, Supuestos, Presupuesto, Mano de obra (jornales 2026, cuadrillas por etapa, cronograma de 40 semanas), Pagos por mes (14 meses, escenario medio-alto).
Supuestos: lote propio, administración delegada dirigida por el Arq. David Rodríguez Levy, tres escenarios de acabados.
Totales: económico $1.290 M · medio-alto $1.677 M · alto $2.275 M. Obra de 40 semanas (≈9,2 meses); 14 meses desde el diseño hasta la mudanza.
