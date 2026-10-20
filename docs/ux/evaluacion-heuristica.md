# Evaluacion heuristica - Equipo Delta

## Plataforma evaluada

**Biblioteca Tec MX** — https://biblioteca.tec.mx/inicio

La elegimos porque todo el equipo la ha utilizado para tareas escolares, se entra con la cuenta institucional sin pagar y tiene tareas de varios pasos que pasan por distintos sistemas (catálogo, colecciones digitales y bases de datos externas).

## Tarea evaluada

> "Quiero encontrar un artículo académico sobre autoritarismo, dentro de ciencias políticas, y abrir su texto completo."

Una integrante ejecutó la tarea mientras los demás observamos sin ayudar. Se detuvo al llegar al recurso (no se descargó nada). Tiempo total: 4:14 minutos.

## Hallazgos

Ordenados de mayor a menor prioridad.

### H1. La biblioteca se cierra al abrir un recurso externo

- **Dónde:** al hacer clic en un recurso desde Colecciones digitales
- **Principio:** consistencia, retroalimentación
- **Qué pasa:** al entrar a un recurso, la página de la biblioteca se reemplaza por la del recurso en lugar de abrirse en una pestaña o ventana nueva. Los filtros y la búsqueda hechos antes se pierden. Es inconsistente con otras opciones: "Material impreso", por ejemplo, se abre en una pestaña nueva y conserva la página de la biblioteca.
- **Consecuencia:** si el usuario quiere probar otro recurso, tiene que regresar y rehacer la navegación y los filtros.
- **Evidencia:** ![H1](evidencias/H1.jpeg)

### H2. El buscador de Colecciones digitales no busca contenido

- **Dónde:** Colecciones digitales → Ciencia política → campo de texto
- **Principio:** mapeo, visibilidad
- **Qué pasa:** al escribir "autoritarismo" en el campo de texto, el resultado fueron colecciones, no artículos. La búsqueda de contenido solo fue posible dentro de la plataforma externa (Gale).
- **Consecuencia:** el usuario no sabe sobre qué actúa el campo de texto y pierde tiempo hasta descubrir que hay que buscar otra vez dentro del recurso.
- **Evidencia:** ![H2](evidencias/H2.jpeg)

### H3. La página de inicio muestra demasiadas opciones a la vez y no queda claro por dónde empezar

- **Dónde:** página de inicio (biblioteca.tec.mx/inicio), primera pantalla
- **Principio:** visibilidad, significante, consistencia
- **Qué pasa:** en la primera pantalla hay más de 30 elementos en los que se puede hacer clic: 5 enlaces en el encabezado, 9 controles en el menú lateral, 6 botones en "Recursos", 6 en "Los más utilizados", el botón "Todas las Colecciones Digitales A-Z", 4 bloques de "Colecciones por Escuela Nacional", y los controles del carrusel (flechas, pausa, luna) más el botón del robot. Varias opciones tienen nombres que sugieren contenido parecido: "Colecciones" (menú lateral), "Todas las Colecciones Digitales A-Z" y "Colecciones por Escuela Nacional"; "Libros electrónicos" y "Biblioteca Digital Multiformato"; "Formato APA" y "Bibliografía Tec"; "Aprende", "Capacitaciones" y "VideoTEC". Ninguna indica en qué se diferencia de las demás. Al hacer la tarea, el usuario dudó antes de decidir dónde hacer clic.
- **Consecuencia:** el usuario no sabe cuál camino lleva a lo que busca; puede entrar al equivocado y tener que regresar, y las funciones realmente importantes (la búsqueda, Préstamo y devolución, Ayuda) compiten con todo lo demás.
- **Evidencia:** ![H3](evidencias/H3.jpeg)

### H4. "0 colecciones digitales encontradas" sin decir por qué

- **Dónde:** Colecciones digitales, al combinar filtros de formato con el término "1968"
- **Principio:** retroalimentación, restricciones
- **Qué pasa:** el sistema muestra "0 colecciones digitales encontradas para: Ciencia política, Libros electrónicos, 1968" sin indicar cuál filtro causó el vacío ni qué hacer. Permite combinar filtros que no devuelven nada.
- **Consecuencia:** el usuario tiene que adivinar qué quitar; en nuestro recorrido tuvo que eliminar los filtros y empezar de nuevo.
- **Evidencia:** ![H4](evidencias/H4.jpeg)

### H5. La apariencia y el comportamiento cambian por completo de una página a otra

- **Dónde:** al pasar de la página de inicio (biblioteca.tec.mx) a cada opción que se abre: Material impreso, Colecciones digitales, Gale
- **Principio:** consistencia
- **Qué pasa:** cada opción que se abre tiene un diseño distinto. La página de inicio tiene encabezado negro con barra de búsqueda, menú lateral, tarjetas y carrusel. El catálogo de material impreso (biblioteca-ils.tec.mx) es una página blanca con un formulario básico, botones con iconos distintos a los del inicio y otro dominio. Los buscadores también cambian de lugar y de nombre en cada sitio, y hay que volver a escribir el tema.
- **Consecuencia:** el usuario siente que salió de la biblioteca cada vez que hace clic y tiene que volver a aprender dónde están la búsqueda, los filtros y la ayuda. Lo aprendido en una pantalla no sirve en la siguiente.
- **Evidencia:** ![H5](evidencias/H5.jpeg)

### H6. Al entrar a catálogos y recursos no hay una ruta visible para regresar a la biblioteca

- **Dónde:** al abrir opciones desde la página de inicio, por ejemplo Material impreso
- **Principio:** visibilidad, consistencia
- **Qué pasa:** en la mayoría de las opciones probadas, la pantalla que se abre no tiene menú de la biblioteca, enlace a "Inicio" ni botón de regreso. En el catálogo de material impreso solo aparecen el logo y un formulario de búsqueda. Para volver hay que cambiar de pestaña cuando se abrió en una nueva.
- **Consecuencia:** el usuario depende del navegador para orientarse. Si la opción reemplazó la página de la biblioteca, pierde su búsqueda, y desde ahí no puede pedir ayuda ni consultar su cuenta.
- **Evidencia:** ![H6](evidencias/H5.jpeg)

### H7. Segundo inicio de sesión con código TOTP

- **Dónde:** al entrar al recurso Opposing Viewpoints
- **Principio:** consistencia
- **Qué pasa:** aunque el usuario ya había iniciado sesión en la biblioteca, el recurso pidió otro inicio de sesión con código TOTP.
- **Consecuencia:** pasos y tiempo extra cada vez que se entra a un recurso; sin aviso previo de que ocurriría.
- **Evidencia:** ![H7](evidencias/H7.jpeg)

### H8. Dos buscadores en la misma pantalla con alcances distintos

- **Dónde:** página de inicio, barra superior y menú lateral
- **Principio:** significante, consistencia, mapeo
- **Qué pasa:** hay dos campos de búsqueda a la vista: "Buscar artículos, libros, publicaciones y más" (barra superior) y "Buscar páginas…" (menú lateral). Los dos se ven como cuadros de búsqueda, pero buscan cosas distintas, y solo la etiqueta lo indica.
- **Consecuencia:** el usuario tiene que leer ambas etiquetas para saber en cuál escribir su tema; si elige el equivocado, obtiene resultados que no esperaba.
- **Evidencia:** ![H8](evidencias/H8.jpeg)

### Lo que sí funciona bien

Una vez dentro de Gale, la búsqueda devolvió *Academic Journals* de inmediato y el acceso al texto completo fue directo.

## Matriz de priorizacion

| Hallazgo | Severidad | Frecuencia | Cuadrante | Por qué |
|---|---|---|---|---|
| H1. La biblioteca se cierra al abrir un recurso | 3 · Mayor | Casi cada uso | Atender primero | Se pierden la búsqueda y los filtros y hay que rehacerlos |
| H2. El buscador de Colecciones no busca contenido | 3 · Mayor | Casi cada uso | Atender primero | Hay que buscar otra vez dentro del recurso para llegar a artículos |
| H3. Demasiadas opciones en el inicio | 3 · Mayor | Casi cada uso | Atender primero | Aparece en la primera pantalla de cada visita y provoca dudas y rutas equivocadas |
| H4. "0 colecciones" sin decir por qué | 3 · Mayor | Pocas veces | Atender después | Obliga a empezar de nuevo, pero solo ocurre con ciertas combinaciones de filtros |
| H5. Interfaz distinta en cada página | 2 · Menor | Casi cada uso | Atender después | Obliga a reaprender, pero la tarea se completó |
| H6. Sin ruta visible de regreso | 2 · Menor | Casi cada uso | Atender después | Se resuelve con el botón Atrás o cambiando de pestaña |
| H7. Segundo inicio de sesión con TOTP | 2 · Menor | Casi cada uso | Atender después | Pasos extra sin aviso, sin provocar errores |
| H8. Dos buscadores con alcances distintos | 2 · Menor | Casi cada uso | Atender después | Se resuelve leyendo las etiquetas |

Ninguno es severidad 4: la tarea se pudo completar. Las propuestas de mejora corresponden a H1, H2 y H3 porque son los de severidad 3 que ocurren en casi cada uso, es decir, los que la matriz marca como "Atender primero".

## Propuestas de mejora

### Mejora para H1

- **Problema:** al abrir un recurso externo se pierde la página de la biblioteca y los filtros aplicados.
- **Propuesta:** hacer que los enlaces a recursos externos abran en una pestaña nueva, con un icono de "se abre en otra ventana" junto al enlace.
- **Principio que resuelve:** consistencia y retroalimentación
- **Resultado esperado:** el usuario conserva su búsqueda y puede comparar varios recursos sin rehacer la navegación.

### Mejora para H2

- **Problema:** el campo de texto busca colecciones, pero el usuario espera que busque contenido.
- **Propuesta:** cambiar la etiqueta del campo a "Buscar colecciones" y, debajo, agregar un acceso visible a "Buscar artículos y revistas" que lleve a la búsqueda de contenido.
- **Principio que resuelve:** mapeo y visibilidad
- **Resultado esperado:** el usuario entiende sobre qué actúa cada campo y llega más rápido a los artículos.

### Mejora para H3

- **Problema:** más de 30 opciones en la primera pantalla, con nombres parecidos y sin jerarquía.
- **Propuesta:** dejar visibles solo la barra de búsqueda y 4 o 5 accesos a las tareas más frecuentes (buscar artículos, renovar préstamo, formato APA, ayuda). Unificar "Colecciones", "A-Z" y "por Escuela" en una sola entrada, y mover lo demás a un menú secundario con descripciones de una línea.
- **Principio que resuelve:** visibilidad y consistencia
- **Resultado esperado:** el usuario identifica por dónde empezar en pocos segundos y baja el riesgo de entrar a la opción equivocada.

## Que aprendimos

- **Lilian:** Aprendí que una plataforma que uso seguido también puede tener muchos problemas que normalmente ignoro. Al evaluar principio por principio, empecé a fijarme en detalles, que antes solo pasaba por alto pero que en realidad hacen el proceso más largo/tedioso de lo que podría ser.
- **Maria:** 
Un aprenziaje que me llevo es que las interfaces puden operar de manera correcta y aun asi presentar fricciones que le causan incomodides a los usuarios al momento de hacer uso de estas lo cual puede generar o que no disfruten su experiencia usando la plataforma o que al corto o largo plazo se vayan por un mejor competidor, en esete caso la bilbiotecTEC genera muchos delays en la cuestion de encontrar materiales en especifico y consultarlos. 
- **Emilio:** Aprendí que una plataforma puede funcionar correctamente y aun así tener problemas de usabilidad que hacen más lenta o confusa una tarea. Al observar el recorrido en la Biblioteca del Tec sin ayudar, fue más fácil identificar momentos de duda y entender la importancia de la visibilidad, la consistencia y la retroalimentación.
- **Salvador** Aprendí que observar a una persona realizar una tarea sin ayudarla permite detectar problemas que normalmente pasan desapercibidos. Durante la busqueda del articulo en biblioteca tecpude ver como pequeños momentos de confusion pueden aumentar el tiempo necesario para completar una tarea y afectar la experiencia del usuario.