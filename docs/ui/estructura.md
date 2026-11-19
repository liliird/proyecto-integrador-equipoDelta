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


## Wireframe de la pantalla principal

1. Quitamos "Versiones" de la navegación porque esa página no existe. Dejamos las mismas 4 opciones que en las otras pantallas: Inicio, Recuperación, Vista previa y Ayuda.
2. Quitamos los sliders de parámetros de la barra lateral porque ninguna gráfica del tablero los usa (son de Vista previa). Dejamos el selector de herramienta como filtro para las gráficas.
3. Cambiamos el título de la gráfica de barras derecha a "Videos de ayuda vistos por herramienta", porque en el sketch tenía casi el mismo título que la gráfica de la izquierda y no coincidía con los datos de log_ayuda.csv.
4. Separamos el botón "Recuperar" de la alerta, porque st.warning no puede tener un botón adentro. Ahora es una alerta con un st.button que lleva a Recuperación.
5. Igualamos el tamaño de los bloques del mismo tipo, porque en el sketch estaban disparejos.
6. Cambiamos los rectángulos grises por componentes del kit: listas desplegables con etiqueta, tarjetas de KPI con número y variación, gráficas con ejes y etiquetas, y una tabla con columnas y filas de ejemplo.
7. Aplicamos jerarquía visual: tres tamaños de texto, negritas solo en lo importante, azul para lo interactivo, morado como acento en la gráfica de línea, verde y rojo solo para estados, y espaciado en múltiplos de 8 con auto layout.
8. Cambiamos el placeholder "Logo" por un nombre de plataforma.

## Problemas que aparecieron con contenido real

- El nombre del KPI "Minutos perdidos por cierre inesperado (prom.)" se salía de la tarjeta cuando las tarjetas quedaron de distinto ancho. Lo resolvimos dejando las tres tarjetas del mismo ancho.
- Los nombres de archivo largos pueden no caber en la columna Archivo de la tabla. Queda pendiente hacer más ancha esa columna y cortar los nombres largos con "…".
- El filtro Proyecto / Archivo puede tener muchas opciones, porque una persona puede tener muchos archivos. Queda pendiente cambiarlo por un campo con búsqueda.

## Prueba de los cinco segundos

Persona: Maria Jose (Quantix)

- ¿Qué crees que hace esta pantalla? "Es como un dashboard de un programa de diseño, ¿no? algo de cuánto tiempo pierdes y de unas herramientas… no sé bien cuáles."
- ¿Qué fue lo primero que viste? "El 12 min en grande y luego el botón azul."
- ¿Qué harías primero si fueras el usuario? "Le picaría al botón azul de Recuperar, porque parece que algo se cerró."

Ajuste: cambiamos "Mi tablero" por "Mi trabajo y recuperación", porque no quedaba claro de qué era el tablero.

## Pendiente para mañana

- Explicar mejor qué son las "herramientas de deformación".
- Resolver los pendientes de contenido real: columna Archivo y filtro con búsqueda.

## Prototipo

Liga: https://www.figma.com/design/mxU6znwG5EIZjLOyv2Hw3q/Equipo-5-Plataforma?node-id=0-1&t=y21Vd86MJ89yVt0Y-1 

Recorrido que cubre: el user flow "Quiero recuperar el trabajo que perdí cuando Illustrator se cerró de golpe". Desde Mi tablero, el usuario ve la alerta de cierre inesperado y da clic en "Recuperar". En Recuperación ve las versiones de cartel_feria.ai con la recomendada marcada, da clic en "Descargar versión" y se abre una ventana de confirmación. Desde ahí regresa a Mi tablero con "Volver a Mi tablero".

También se puede llegar al estado vacío desde el filtro Herramienta de deformación y regresar al tablero con "Restablecer filtros". Desde todas las pantallas se puede volver a Inicio con la barra lateral.

El filtro Herramienta de deformación lleva directo al estado vacío como atajo provisional, para simular que el usuario eligió una herramienta sin resultados. En la plataforma real, el desplegable mostrará las opciones.

Quedó fuera: las pantallas de Vista previa y Ayuda, los filtros mostrando resultados distintos y los botones que no están en el user flow.

## Prueba del prototipo

Tarea: "Illustrator se te cerró de golpe mientras trabajabas en el cartel de la feria. Recupera lo que llevabas."
Probó: integrante del Equipo Quantix

### Dónde dudó
- En el tablero tardó unos 3 segundos leyendo lo más grande (los números de los KPIs) y luego dio clic en el botón azul "Recuperar". No dudó para encontrarlo.
- En Recuperación preguntó si podía dar clic donde fuera y le dio clic a la fila resaltada de la tabla de versiones, esperando que hiciera algo. Después vio el botón "Descargar versión".
- Cuando se abrió la ventana de confirmación, preguntó si ya estaba bien antes de dar clic en "Volver a Mi tablero".

### Lo que dijo textual
- "¿Puedo hacer clic donde sea?"
- "¿Ya está bien?"

### Qué vamos a cambiar
- Hacer que las filas de la tabla de versiones se puedan seleccionar, y que al elegir una se actualicen la vista previa y el detalle.
- Agregar un texto como "Elige una versión y descárgala" para que sepa qué hacer en Recuperación.
- Cambiar la confirmación para que deje claro que terminó.

Ajustado en clase: la confirmación ahora tiene una palomita verde y dice "Listo, recuperaste tu trabajo. Ábrelo en Illustrator para seguir trabajando."
Queda pendiente: filas seleccionables en la tabla de versiones y el texto de ayuda en Recuperación.

## Sound bite

Elegida: "Diseñadores en Illustrator: si el programa se cierra, tu trabajo no se va con él."

La elegimos porque es la única que dice para quién es (diseñadores en Illustrator) y qué resuelve (no perder el trabajo).

Otras que consideramos:
- "Recupera en un clic lo que Illustrator te hizo perder."
- "Para diseñadores que no quieren volver a empezar desde cero."
- "Tu respaldo y tu ayuda, sin salir de Illustrator."
- "Menos minutos perdidos, más tiempo diseñando."

## Elevator pitch

¿Cuántas veces se te ha cerrado Illustrator justo antes de guardar? En nuestras entrevistas, los diseñadores nos contaron que cada cierre les cuesta minutos de trabajo, y que cuando no saben usar una herramienta terminan buscando tutoriales fuera del programa. Illustrator les muestra cuánto trabajo han perdido, les deja recuperar su última versión en un clic y les enseña cada herramienta sin salir de su trabajo. No lo imaginamos: lo diseñamos con usuarios reales y lo probamos con personas que nunca lo habían visto. Dennos quince minutos para mostrarles el prototipo.

## Pendientes de diseño

- Pasar a wireframe las pantallas de Vista previa y Ayuda.
- Hacer seleccionables las filas de la tabla de versiones y agregar el texto de ayuda en Recuperación.
- Hacer más ancha la columna Archivo de la tabla de sesiones y cortar los nombres largos con "…".
- Cambiar el filtro Proyecto / Archivo por un campo con búsqueda, porque una persona puede tener muchos archivos.
- Hacer que el filtro Herramienta de deformación muestre sus opciones en lugar de ir directo al estado vacío.