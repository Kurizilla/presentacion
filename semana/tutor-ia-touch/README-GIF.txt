RANURA DEL GIF · Tutor «Enséñame»

1. Copiar el GIF a:  media/ensename.gif
2. En index.html, buscar el bloque  <script id="config-gif">  (justo después de <body>) y cambiar:
       window.TUTOR_GIF = '';
   por:
       window.TUTOR_GIF = 'media/ensename.gif';
3. Listo. Al abrir «Tutor Enséñame», el GIF reemplaza el video, los cuatro subtítulos sincronizados
   pasan a cuatro tarjetas genéricas (Explica · Escribe · Dibuja · Se adelanta) y la nota al pie cambia.
   Con la variable vacía se muestra el video actual (media/tutor.mp4).
La ranura está en la lámina S09, dentro del marco del video: <img id="gif-ensename" class="gif-slot">.
