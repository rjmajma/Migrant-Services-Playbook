# Ejemplo: cómo leer un tablero de empleo

Plataforma es un ejemplo de software para explorar el empleo formal en Paraná, Brasil. Sus mapas y tableros permiten examinar patrones por lugar y periodo. Esta página reúne una ilustración guiada, una captura de la interfaz real y preguntas que conviene hacer al revisar su código fuente.

Úsala para conversar sobre cómo leer un tablero o evaluar una herramienta de análisis existente. Complementa las orientaciones de la guía sobre evidencia y selección de software. No muestra un proceso de registro inicial ni de gestión de casos.

## Lee las cifras antes de usarlas

Supón que una colega reporta que el empleo subió en tres meses. Antes de usar esa afirmación en una conversación de planeación, revisa la actividad detrás del total, los cambios dentro del periodo y si faltan registros.

La ilustración de abajo usa datos sintéticos creados para la guía. Es independiente de la aplicación Plataforma. Usa sus tres vistas guiadas:

1. **Vista de tres meses:** compara las contrataciones y las bajas de Maringá con su cambio neto. Un cambio neto pequeño puede ocultar mucha actividad.
2. **Vista de febrero:** revisa si el aumento general se sostiene en un solo mes.
3. **Registros faltantes:** distingue un resultado vacío de un conteo verificado de cero.

<iframe class="demo-frame" src="assets/demo.es.html" title="Ejemplo guiado de tablero: compara totales, cambios mensuales y registros faltantes con datos sintéticos" loading="lazy"></iframe>

<p class="demo-links"><a href="assets/demo.es.html">Abrir el ejemplo guiado por separado</a></p>

## Qué se puede concluir

En esta muestra, Maringá tiene 404 contrataciones y 356 bajas en tres meses: un aumento neto de 48. Solo febrero tiene 110 contrataciones y 142 bajas: una caída neta de 32. Por lo tanto, una descripción del periodo completo tiene que reconocer la variación que hay dentro de él.

La vista de registros faltantes no tiene filas de muestra para la combinación seleccionada. Antes de interpretar un vacío equivalente en datos reales, revisa la cobertura y la forma de recolección. Un resultado vacío no demuestra que no hubo actividad.

Estas medidas describen movimientos de empleo, no personas únicas. No explican por qué cambió el empleo ni si un servicio lo provocó. Para evaluar un programa de derivación también se necesitarían resultados definidos para las personas participantes y evidencia sobre el proceso de derivación. Esa es la distinción detrás de las preguntas sobre el desempeño del servicio en el [Módulo 1](module-1.html#14-poca-visibilidad-sobre-el-desempeno-del-sistema).

## Evalúa el código fuente

El [repositorio público](https://github.com/gutsiak-tech/plataforma) sirve para otra tarea: examinar lo que haría falta para operar y mantener una herramienta de análisis. No es una recomendación de producto de gestión de casos.

| Pregunta de revisión | Qué examinar |
|---|---|
| ¿Responde la pregunta que nos interesa? | Compara los indicadores y filtros disponibles con las decisiones que tu equipo necesita tomar. |
| ¿El equipo puede obtener los datos necesarios? | Lee los requisitos de datos. El conjunto de datos procesado completo no está incluido en el repositorio. |
| ¿El equipo puede reutilizar el código? | Confirma la licencia y las condiciones de reutilización con quien mantiene el proyecto; que el código sea público no basta para tener permiso. |
| ¿Qué implicaría operarlo? | Revisa las instrucciones de instalación y las dependencias de software, e identifica quién lo alojaría, resolvería fallas y lo actualizaría. |
| ¿Las definiciones de los datos son claras? | Pide a una persona desarrolladora que rastree un indicador que se muestra hasta sus campos de datos y que revise cómo se manejan los valores faltantes. |

Usa estas preguntas junto con la [comparación de opciones de software del Módulo 4](module-4.html#43-compara-las-opciones). Las personas desarrolladoras pueden usar el [anexo técnico](technical-appendix.md#a2) para conectar la inspección del código con la revisión de la implementación.

## Cómo se ve Plataforma

Esta es una captura del frontend real del repositorio público, ejecutado localmente. Los valores que se muestran son datos sintéticos de demostración, incluidas respuestas de muestra adicionales preparadas para esta vista previa. Las etiquetas de fuente de datos se modificaron para identificar los valores como simulados.

<figure>
<a href="assets/plataforma-demo.png"><img src="assets/plataforma-demo.png" width="1440" height="1470" loading="lazy" alt="Tablero real de Plataforma en portugués, con datos sintéticos: filtros de mes y estado, indicadores de empleo y salario, y gráficas de barras por país y municipio. Un aviso indica que la vista es una demostración local y no resultados publicados."></a>
<figcaption>Interfaz de Plataforma, capturada localmente el 2 de diciembre de 2026. Todas las cifras son ilustrativas. Selecciona la imagen para verla en tamaño completo.</figcaption>
</figure>

[Ver el repositorio de Plataforma](https://github.com/gutsiak-tech/plataforma) · [Ver el frontend en la revisión capturada](https://github.com/gutsiak-tech/plataforma/tree/5e518969643450355377807dfaf9d367dab5acf3/services/web-frontend)

La captura muestra la interfaz de la aplicación; no demuestra que esté lista para producción ni que tenga un impacto medido. La demostración de la guía funciona por completo en el navegador, no se conecta a Plataforma y no recoge información sobre quienes la visitan.

> **AUTOR P07 — Confirmar el crédito del proyecto, cómo describir la contribución de nuestro equipo y el enlace público preferido para la demostración.** La captura local y la ilustración de la guía ya están disponibles. No se ha confirmado una versión pública alojada de la plataforma completa. [Resolver P07](open-questions.md#q07).
