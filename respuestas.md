# Laboratorio 9 Respuestas

## Qué creemos que va a pasar si presionamos el botón cinco veces seguidas

Creemos que al presionar el botón se va a sumar 1 y se va a imprimir ese 1 una sola vez.

## Pregunta 1
**¿Por qué el contador nunca pasa de 1, por más veces que presionen el botón?**

Porque cada vez que presionamos el botón, se vuelve a ejecutar todo el archivo completo. Entonces la línea donde se le asigna 0 al contador también se vuelve a ejecutar y este se reinicia antes de sumar, por eso siempre queda en 1.

## Pregunta 2
**Si quisieran que el valor se conservara entre una interacción y la siguiente, ¿dónde tendría que guardarse?**

Tendría que guardarse en un lugar aparte que no se borre cada vez que se presiona el botón, porque las variables normales se reinician cada vez.

## Elementos del wireframe que no pudimos construir igual

- **Aviso de cierre inesperado:** lo hicimos con una caja con borde y columnas para meter el botón "Recuperar", pero no pudimos ponerle el color como en el diseño.
- **Indicadores:** el texto "vs. periodo anterior" quedó dentro de la etiqueta de color y no al lado como en el wireframe.
- **Tabla de últimas sesiones:** las etiquetas rojas de "Inesperado" se ven como texto normal en st.dataframe.
- **Menú de navegación:** en el wireframe es una lista de opciones con ícono. Nosotros lo pusimos con st.radio, que se ve como una lista con circulitos para elegir, sin íconos, y todavía no cambia de pantalla.


# Laboratorio 10 - Medición del caché

|                    | Primera carga | Al mover el filtro      |
|--------------------|---------------|-------------------------|
| Sin @st.cache_data | 4 s           | 2.5 s (aprox. cada vez) |
| Con @st.cache_data | 4 s           | 0.2 s                   |

Conclusión: sin caché, cada vez que movemos un filtro Streamlit vuelve a leer el archivo completo, así que tarda unos 2.5 segundos cada vez. Con @st.cache_data solo tarda la primera carga, porque después usa el resultado que ya tenía guardado.

# Laboratorio 11 - Bitácora de comparación Streamlit vs Dash

**¿Qué les resultó más fácil en Dash que en Streamlit?**
Acomodar los elementos como en el wireframe. Con display: flex pudimos poner la barra lateral, el aviso con fondo de color y el botón adentro, cosas que en Streamlit no quedaban igual. También fue útil definir los estilos una vez y reutilizarlos.

**¿Qué les resultó más difícil o más lento?**
Escribir el layout, porque hay que anidar muchos corchetes y paréntesis y es fácil perder la cuenta. También es más código: en Streamlit con una línea salía un indicador y aquí hay que armar cada tarjeta con su estilo. Además, a veces la página no se actualizaba sola y tuvimos que detener y volver a correr la app.

**¿Hay algo de su wireframe que en Streamlit no pudieron construir y en Dash sí?**
Sí: el aviso de cuentas en mora con fondo de color y el botón dentro, el menú lateral con la opción seleccionada resaltada y la línea debajo del título.

**Con lo visto hasta hoy, ¿con cuál se inclinan? ¿Por qué?**
La mayoría del equipo se inclina por Streamlit, porque es más sencillo de programar y no todos tenemos mucha experiencia en programación, con pocas líneas se arma el tablero y es más fácil que todos podamos entender y modificar el código. Una persona del equipo se inclina un poco por Dash, porque nos deja acercarnos más al diseño del wireframe, y quien tiene más experiencia programando podría encargarse de esa parte.