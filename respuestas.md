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