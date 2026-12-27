---
layout: default
title: "Herramientas gratuitas de restauración de cine"
nav_exclude: true
permalink: /tools/es/
tools_lang: es
description: "Cinco herramientas gratuitas y de código abierto para restaurar películas escaneadas en archivos pequeños: inestabilidad de ventanilla, parpadeo, polvo en un fotograma y color desvanecido."
---

<div lang="es">

<h1>Herramientas gratuitas de restauración de cine</h1>

<p class="text-small text-grey-dk-100">También disponible en <a href="{{ '/tools/' | relative_url }}">English</a>.</p>

<p>Cinco herramientas gratuitas y de código abierto para problemas comunes en escaneos de película de 16 mm, 35 mm y Super 8, pensadas para archivos fílmicos pequeños, docentes y proyectos independientes de preservación. Cada una tiene su propio repositorio, con descargas e instrucciones.</p>

<p>Conserva intacto el escaneo original de preservación y trabaja siempre sobre una copia. Estas herramientas corrigen inestabilidad mecánica, parpadeo, polvo transitorio y desvanecimiento de tintes que aún sobreviven, sin inventar detalle de imagen. Cuando un tinte o la imagen se perdieron por completo, consulta los <a href="{{ '/research-status/' | relative_url }}">flujos experimentales con aprendizaje automático</a> (en inglés) o la <a href="{{ '/fiat-ifta-2026-companion/es/' | relative_url }}">página en español de la charla en FIAT/IFTA 2026</a>, documentados por separado.</p>

<h2 id="que-herramienta-usar">Qué herramienta usar para cada problema</h2>

<p>En un flujo habitual de archivo pequeño, aplica solo los pasos que el material realmente necesita, en este orden:</p>

<ul>
  <li><strong>La imagen se mueve, salta o bascula en la ventanilla (<em>gate weave</em>):</strong> <a href="https://github.com/fabiocolor/FilmGate-Stabilizer">FilmGate Stabilizer</a> sigue las perforaciones, las líneas entre fotogramas o los bordes expuestos de la imagen y estabiliza el encuadre, con corrección opcional de rotación y de variación de altura en copias encogidas. El plugin principal requiere que el escaneo muestre al menos un borde o fila de perforaciones; incluye además <em>SceneLock</em> (experimental) para planos sin bordes visibles.</li>
  <li><strong>El brillo o el color parpadean entre fotogramas (<em>flicker</em>):</strong> <a href="https://github.com/fabiocolor/fabiocolor-deflicker">Fabiocolor Deflicker</a> nivela el parpadeo de exposición o copiado y devuelve después el grano original y el detalle fino de la película. Requiere una tarjeta gráfica compatible (no tiene modo CPU). En Mac requiere Apple Silicon.</li>
  <li><strong>Polvo, motas y suciedad en fotogramas individuales:</strong> <a href="https://github.com/fabiocolor/Advanced-Dirt-Removal">Advanced Dirt Removal</a> rellena las motas de un solo fotograma (y fotogramas repetidos, como material de 16 o 18 fps en una línea de tiempo de 24 fps) a partir de los fotogramas vecinos. Los modelos de IA opcionales integrados solo protegen el detalle real en movimiento (<strong>Auto recovery</strong>) y proponen máscaras de suciedad de un fotograma (<strong>Dirt check</strong> / <strong>Find dirt</strong>); no generan imagen nueva. Las rayas persistentes de varios fotogramas y los pelos fijos en ventanilla no se tocan. El video entrelazado debe desentrelazarse antes. Este plugin OFX nativo y la herramienta de línea de comandos <code>adr</code> reemplazan a la antigua macro de DaVinci Resolve / Fusion.</li>
  <li><strong>Una copia en color se puso rosa, roja, magenta o amarilla por desvanecimiento:</strong> <a href="https://github.com/fabiocolor/Faded-Balancer-OFX">Faded Balancer Pro</a> equilibra en densidad óptica el color que aún sobrevive (desvanecimiento de uno o dos canales), con memoria compartida de rollo, igualación con fotograma de referencia y exportación de LUT <code>.cube</code>. Funciona tanto en DaVinci Resolve gratuito como en Studio y en otros anfitriones OFX. No puede recuperar un tinte que desapareció por completo en el ruido del escáner; para esos casos, consulta <a href="{{ '/colour-recovery/' | relative_url }}">recuperación de color desvanecido</a> o <a href="{{ '/temporal-cbcr/' | relative_url }}">Temporal CbCr</a>.</li>
  <li><strong>El mismo desvanecimiento, con control manual de canales en Resolve Studio:</strong> <a href="https://github.com/fabiocolor/Faded-Balancer-DCTL">Faded Balancer DCTL</a> es un archivo de texto plano para DaVinci Resolve Studio 19.1 o posterior (no funciona en la versión gratuita de Resolve). Es la herramienta con la que se equilibró el escaneo de <em>Candy Candy</em> antes de llevarlo a Nuke. Sigue recibiendo correcciones de errores, mientras que las funciones nuevas van a Faded Balancer Pro.</li>
</ul>

<h2 id="donde-funcionan">Dónde funcionan</h2>

<p>Las cuatro primeras son plugins OpenFX (OFX) para macOS, Windows y Linux. Cargan en DaVinci Resolve, Nuke, Natron, Filmworkz Phoenix / Nucoda, DIAMANT-Film DustBuster+ y otros programas compatibles con OFX; cada repositorio detalla exactamente qué anfitriones y versiones fueron probados. La versión gratuita de DaVinci Resolve también carga plugins OFX, aunque las pruebas de lanzamiento hasta ahora se hicieron en Resolve Studio 21. Faded Balancer DCTL requiere Resolve Studio. Adobe Premiere Pro y After Effects no cargan plugins OFX.</p>

<p>FilmGate Stabilizer (<code>fgs_cli</code>), Fabiocolor Deflicker (<code>fabiocolor-deflicker</code>) y Advanced Dirt Removal (<code>adr</code>) también incluyen herramientas independientes de línea de comandos para secuencias DPX y OpenEXR, sin necesidad de abrir un editor.</p>

<p>Los instaladores no están firmados digitalmente; cada lanzamiento incluye sumas de verificación <code>SHA256SUMS</code> e instrucciones de instalación manual.</p>

<h2 id="licencia">Licencia</h2>

<p>El código fuente de las cinco herramientas es MIT. Los modelos de IA incluidos dentro de Advanced Dirt Removal (<code>recovery-model.bin</code> y <code>figue-model.bin</code>, usados únicamente para recuperación automática de detalle y detección de suciedad) tienen licencia CC BY-NC 4.0, solo para uso no comercial.</p>

</div>
