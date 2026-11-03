# Estructura de la plataforma - Equipo Delta

## Archivo de Figma

https://www.figma.com/design/mxU6znwG5EIZjLOyv2Hw3q/Equipo-5-Plataforma?node-id=1-3&t=Z3TdEDf98Q7D3Xqt-1 

Exportaciones en esta carpeta: sketches.png, user-flow.png y sitemap.png.

## Pantallas

- **Inicio (Mi tablero):** es la pantalla de entrada. Muestra 3 KPI, la alerta de cierre inesperado, la gráfica de minutos perdidos por semana, dos gráficas de barras por herramienta y la tabla de sesiones. Da la vista general de la plataforma.
- **Recuperación de versiones:** sirve para recuperar el trabajo perdido cuando Illustrator se cierra de golpe. Tiene el historial de versiones por archivo, la miniatura de la versión elegida y el botón para descargarla.
- **Vista previa de deformación:** sirve para probar una herramienta de deformación (Arco, Bandera, Ondulado, Torcer) y ver el antes y el después en vivo, y para registrar si se logró a la primera.
- **Ayuda en contexto:** da un video de menos de 1 minuto por herramienta y registra si la duda se resolvió sin salir del programa.

Todas son públicas, porque la plataforma es de uso individual y no tiene inicio de sesión ni administración.

## Trazabilidad con UX

- **Requerimiento 1 (pérdida de progreso):** la plataforma guarda una versión de recuperación automáticamente cada cierto tiempo y, si se cierra de forma inesperada, ofrece recuperarla al abrir de nuevo. KPI: minutos de trabajo perdidos por cada cierre inesperado. Pantallas: Recuperación de versiones (ahí se recupera) e Inicio (KPI, alerta y gráfica semanal).
- **Requerimiento 2 (deformación y manejo vectorial):** al elegir una herramienta de deformación, la plataforma muestra una vista previa en vivo del resultado antes de aplicarlo. KPI: porcentaje de usuarios que completan una tarea de deformación en el primer intento. Pantallas: Vista previa de deformación (ahí se prueba y se registra el intento) e Inicio (KPI y gráfica por herramienta).
- **Requerimiento 3 (ayuda fuera del programa):** cada herramienta tiene dentro del panel un video corto (de menos de 1 minuto) con un ejemplo de uso. KPI: porcentaje de consultas de ayuda que se resuelven sin salir del programa. Pantallas: Ayuda en contexto (ahí está el video y se registra si resolvió la duda) e Inicio (KPI y gráfica por herramienta).

Las cuatro pantallas atienden al menos un requerimiento, así que ninguna sobra.

## Origen de los datos

Inicio:
- KPI minutos perdidos: log_sesiones.csv (ts_cierre menos ts_ultimo_guardado)
- KPI % deformaciones a la primera: log_deformacion.csv (exito_primer_intento)
- KPI % dudas resueltas: log_ayuda.csv (clics_video y busquedas_externas)
- Alerta de cierre inesperado: log_sesiones.csv (tipo_cierre = "inesperado")
- Gráfica de línea por semana: log_sesiones.csv agrupado por semana
- Gráficas de barras por herramienta: log_deformacion.csv y log_ayuda.csv agrupados por herramienta
- Tabla de sesiones: log_sesiones.csv

Recuperación de versiones:
- KPI última versión guardada y minutos en riesgo: log_versiones.csv y log_sesiones.csv (cálculo)
- Tabla de versiones y filtros: log_versiones.csv
- Miniatura: carpeta /versiones (por definir)
- Descargar versión: carpeta /versiones (archivo .ai)

Vista previa de deformación:
- Herramienta: catálogo propio de herramientas
- Intensidad y dirección: parámetros del usuario
- Gráfica antes y después: forma_ejemplo.csv y una función de deformación en numpy
- Registro del intento: se escribe en log_deformacion.csv
- Explicación de parámetros: por definir

Ayuda en contexto:
- Herramienta, búsqueda, video, pasos y videos relacionados: catalogo_videos.csv (los videos y sus URL por definir)
- Registro de si resolvió la duda: se escribe en log_ayuda.csv

## Decisiones y dudas

Lo que dejamos fuera y por qué:
- Inicio de sesión, perfiles y administración: la plataforma es de uso individual y ningún requerimiento del Laboratorio 5 los pide.
- Pantalla de carga de información y de configuración: los datos salen de los registros del editor y de las carpetas.
- Pantalla de detalle: el desglose por herramienta cabe como sección del Inicio.

Lo que nos falta resolver:
- Definir de dónde salen las miniaturas de las versiones y dónde se aloja la biblioteca de videos.
- Definir el contenido de la explicación de parámetros de la Vista previa.
- Corregir en Figma: la barra lateral del Inicio dice "Versiones" y debería decir "Recuperación"; la segunda gráfica de barras del Inicio debe ser de dudas resueltas por herramienta; el selector de herramienta con sliders pertenece a la Vista previa; en el mapa de sitio faltan log_deformacion.csv, log_ayuda.csv y forma_ejemplo.csv como servicios externos.