# Guía de Servicios Digitales para Personas Migrantes

**Borrador de trabajo, revisado el 2 de diciembre de 2026.** Las preguntas para el autor aparecen donde surgen y se reúnen en [Preguntas abiertas](open-questions.md). Resuélvelas antes de publicar.

## Introducción

Quienes buscan servicios para personas migrantes a veces tienen que entregar la misma información a varias instituciones, seguir instrucciones contradictorias y volver varias veces para completar un trámite. El personal dedica tiempo a revisar expedientes y coordinar derivaciones, muchas veces sin saber con claridad qué pasa después.

Esta guía ayuda a los equipos de gobierno y a las organizaciones aliadas a mejorar esos servicios. Úsala para definir un problema, decidir si un cambio digital ayudaría, planear un piloto y evaluar si conviene ampliarlo. Adapta las recomendaciones a las responsabilidades, los recursos y los requisitos legales de tu contexto.

## A quién va dirigida

La guía principal está pensada para directores de servicios, gerentes de programa, asesores de política pública, autoridades de gobierno y equipos de proyecto. Se centra en decisiones y formas de trabajo. Los equipos técnicos pueden usar el [anexo técnico](technical-appendix.md) para la implementación y las verificaciones operativas. El [glosario](glossary.md) explica los términos que se usan en ambos.

## Cómo usarla

- **Si estás considerando un cambio:** empieza por los Módulos 1 y 2 y luego revisa el área de servicio que corresponda.
- **Si estás planeando un piloto:** usa los Módulos 3 a 7 para definir el trabajo, el equipo y las responsabilidades.
- **Si operas o amplías un servicio:** usa los Módulos 8 y 9 para revisar resultados, financiamiento, confiabilidad y protección de datos personales.

## Contenido

1. [Entender dónde fallan los servicios](#module-1)
2. [Evaluar la preparación y decidir por dónde empezar](#module-2)
3. [Mejorar el registro inicial](#module-3)
4. [Elegir y sostener un sistema de gestión de casos](#module-4)
5. [Hacer un piloto y aprender de él](#module-5)
6. [Diseñar con las personas que usan el servicio](#module-6)
7. [Coordinar entre instituciones](#module-7)
8. [Decidir si ampliar y cómo hacerlo](#module-8)
9. [Mantener el servicio seguro y confiable](#module-9)

Material de apoyo: [Anexo técnico](technical-appendix.md) · [Glosario](glossary.md) · [Recursos y enlaces por agregar](resources.md) · [Historial de versiones](version-history.md)

# PARTE I: LAS BASES DE LA REFORMA DIGITAL


---

<a id="module-1"></a>

## Módulo 1. Entender dónde fallan los servicios

Antes de elegir herramientas o proveedores, identifica en qué momentos a las personas les cuesta obtener ayuda y en qué tareas el personal repite trabajo. Los ejemplos de abajo muestran problemas que pueden surgir cuando las instituciones y las organizaciones aliadas recogen información por separado, siguen procesos distintos o no pueden coordinar derivaciones.

### 1.1 Información y documentación fragmentadas

Las instituciones y las organizaciones aliadas suelen registrar información sobre la misma persona en sistemas separados. El registro inicial es el primer proceso en el que se recoge información y se evalúa qué ayuda necesita alguien.

#### Cómo ocurre en la práctica

- Una oficina municipal de desarrollo social registra los datos iniciales en una base de datos interna.
- Una agencia de empleo asigna su propio número de participante para los programas de colocación laboral.
- Una autoridad nacional gestiona la regularización (el proceso para obtener una situación migratoria regular) en otro sistema. El proceso y los requisitos varían según el país.
- Las ONG llevan hojas de cálculo para dar seguimiento a la asistencia y al apoyo con documentos.

Cuando cada sistema usa un identificador distinto, es más difícil relacionar los registros. La interoperabilidad significa que los sistemas pueden intercambiar información y usarla correctamente. Vincular registros debe responder a un propósito acordado, y cada institución debe acceder solo a la información que necesita.

#### Problemas que resultan

- Las personas migrantes tienen que entregar los mismos documentos una y otra vez en distintas instituciones, lo que además puede generar registros duplicados.
- El personal que gestiona casos verifica la información a mano por correo o por teléfono.
- Los empleadores no pueden validar fácilmente la situación documental.
- Ninguna institución tiene una vista unificada del historial de servicios.

> **Escenario de ejemplo**
>
> Una persona migrante solicita apoyo de vivienda temporal. La ciudad crea un número de caso local que, idealmente, la acompaña en todos sus trámites con el gobierno.
>
> Semanas después, la misma persona se inscribe en un programa de capacitación laboral, que genera otro identificador y le pide volver a entregar su información. Cuando cambia su situación migratoria, ninguno de los dos sistemas se actualiza automáticamente.
>
> La persona enfrenta retrasos y confusión. Las instituciones duplican el trabajo de verificación. Ninguna tiene un registro claro de los servicios que la persona ha recibido.

---

### 1.2 Gestión de casos desconectada entre instituciones

Aun cuando existen herramientas digitales, muchas veces funcionan de manera aislada y es difícil compartir información. Esto provoca un seguimiento irregular y datos menos confiables sobre resultados y necesidades por territorio.

> **Escenario de ejemplo**
>
> Una persona migrante recibe atención psicológica y la derivan a un programa municipal de empleo. Como los sistemas no están conectados, tiene que volver a inscribirse y entregar toda su información. Si abandona el programa de empleo, no hay forma de relacionarlo con otras necesidades, como los trámites del permiso de trabajo. A nivel de sistema, quienes diseñan políticas no pueden saber cuántas personas migrantes pasan del registro inicial al empleo dentro de un plazo definido.

---

### 1.3 Dificultad para encontrar y usar los servicios

Desde el punto de vista de las personas usuarias, los sistemas de servicios suelen parecer confusos e impredecibles. Aunque los programas existan, entender cómo acceder a ellos exige moverse entre varias instituciones, sitios web y canales informales de información.

Un sitio municipal puede describir el apoyo de vivienda, mientras los requisitos migratorios aparecen en un portal nacional y las citas se agendan en otro lugar. Las personas tienen que averiguar cómo encajan esos pasos.

Cuando cambian los requisitos, las instituciones deben actualizar todas las orientaciones relacionadas. La información inconsistente puede llevar a solicitudes incompletas y a visitas repetidas para aclarar el siguiente paso.

> **Escenario de ejemplo**
>
> Una persona migrante recién llegada intenta entender cómo regularizar su situación. Encuentra tres páginas web con información contradictoria. Tiene que agendar una cita en persona. No queda claro qué documentos necesita. Después de presentar su solicitud, no hay forma digital de consultar el avance. El resultado: visitas presenciales repetidas, desinformación y mayor exposición a abusos.

---

### 1.4 Poca visibilidad sobre el desempeño del sistema

La fragmentación no solo afecta a las personas migrantes. También limita la capacidad de los gobiernos para entender cómo funcionan sus sistemas. Hasta las preguntas operativas más básicas se vuelven difíciles de responder:

- ¿Cuánto tarda en promedio una persona migrante en pasar del registro inicial al empleo?
- ¿En qué etapa abandona el proceso la mayoría de los solicitantes?
- ¿Dónde se concentran los cuellos de botella en la documentación?
- ¿Qué barrios tienen la mayor demanda de servicios?

Sin definiciones acordadas y registros confiables, el personal tal vez tenga que conciliar datos a mano para responder estas preguntas. Empieza por definir cada indicador, su fuente y quién lo mantendrá.

> **AUTOR P02 — Confirmar si las cifras de abajo y el ejemplo de servicios de salud del Módulo 2 son ilustrativos o documentados. Son cifras de borrador sin verificar.** [Resolver P02](open-questions.md#q02).

| Indicadores útiles para entender el sistema | Ejemplo de dato |
|---|---|
| Del registro inicial a la evaluación de elegibilidad | 4 días hábiles |
| Tasa de abandono por etapa | 1,200 registros iniciales. De ellos: 980 completaron la evaluación (82 %), 650 subieron documentos (66 % de la etapa anterior), 520 fueron aprobados |
| Concentración geográfica de la demanda | Barrio A: 610 / B: 420 / C: 290 |

---


<a id="dashboard-example"></a>

#### Ejemplo: lee las cifras antes de usarlas

Un equipo que planea apoyos de empleo puede usar datos del mercado laboral junto con sus propios registros de servicio. [Plataforma](https://github.com/gutsiak-tech/plataforma), un proyecto para explorar el empleo formal en Paraná, Brasil, ilustra este tipo de análisis. Sus gráficas pueden dar contexto, pero no muestran cuánto tarda un trámite ni dónde falla una derivación.

Usa las vistas guiadas de abajo para practicar tres revisiones que también importan al analizar cifras de un servicio: mirar detrás de un total neto, comparar periodos y distinguir entre registros faltantes y actividad en cero. **Todas las cifras son sintéticas. Esta ilustración se creó para la guía y es independiente de la aplicación Plataforma.**

1. Selecciona **Vista de tres meses**. Compara las contrataciones y las bajas de Maringá con su cambio neto.
2. Selecciona **Vista de febrero**. ¿El aumento general describe todos los meses?
3. Selecciona **Registros faltantes**. ¿Qué revisarías antes de tratar el resultado vacío como un cero?

<iframe class="demo-frame" src="assets/demo.es.html" title="Ejemplo guiado de tablero: compara totales, cambios mensuales y registros faltantes con datos sintéticos" loading="lazy"></iframe>

En esta muestra, el aumento de 48 en tres meses en Maringá incluye una caída de 32 en febrero. El total oculta un patrón mensual distinto, y la vista de registros faltantes deja un vacío que hay que verificar. Ninguna de las dos observaciones explica qué pasó en un servicio.

**Aplica estas revisiones a tu servicio:** elige un indicador de la tabla anterior. Anota su definición, el periodo que cubre, la fuente y los registros faltantes, y luego nombra a quién lo verificará. Usa esa evidencia para decidir qué investigar en las secciones 1.5 a 1.7.

<p class="demo-links"><a href="plataforma.html">Ver la captura real de Plataforma y las notas sobre el código fuente</a> · <a href="assets/demo.es.html">Abrir el ejemplo guiado por separado</a></p>

> **AUTOR P07 — Confirmar el crédito del proyecto, la contribución de nuestro equipo y el enlace público preferido para la demostración.** [Resolver P07](open-questions.md#q07).

### 1.5 Elige un cambio que atienda el problema

Poner un formulario en línea puede dejar intactos la captura repetida de datos y las verificaciones manuales. Antes de comprar software, mapea los pasos que deben completar las personas y el personal. Decide qué pasos se pueden simplificar, qué información se puede reutilizar legalmente y quién será responsable del proceso rediseñado.

Un cambio digital puede ayudar, pero un cambio de política, orientaciones más claras o una mejor coordinación pueden resolver el problema de forma más directa.

---

### 1.6 Qué implica una mejora digital

Entre las mejoras útiles están pedir menos información, dar orientaciones más claras para la solicitud, coordinar derivaciones y darle al personal un registro confiable de lo que debe pasar después. Prueba el cambio propuesto con las personas que usarán y operarán el servicio.

Recoge y vincula solo la información necesaria para el propósito acordado. Mantén rutas presenciales y con acompañamiento para quienes las necesiten. Consulta el [GOV.UK Service Standard](https://www.gov.uk/service-manual/service-standard) como referencia para diseñar servicios en varios canales.

---

### 1.7 Decide qué investigar primero

Elige un problema del servicio e identifica qué necesitas saber antes de actuar. Usa el Módulo 2 para evaluar si las instituciones, el personal, el financiamiento y el marco legal pueden sostener un piloto.

---

<a id="module-2"></a>

## Módulo 2. Evaluar la preparación y decidir por dónde empezar

Usa esta evaluación para acordar qué debe estar listo antes de que empiece un piloto. Incluye a quienes dirigen el servicio, al personal de primera línea, a los equipos de tecnología, a las asesorías jurídicas y al personal de finanzas o compras. Las respuestas distintas ayudan a identificar supuestos que hay que resolver.

### 2.1 Evaluación de preparación

Conversen sobre las cinco áreas de abajo. Registra la evidencia que respalda cada valoración y asigna la siguiente acción a una persona con nombre. Es una herramienta para conversar, no un instrumento de puntuación validado.

| Área | Estado: no listo, parcialmente listo o listo | Evidencia | Siguiente acción y responsable |
|---|---|---|---|
| Claridad del problema | | | |
| Acuerdo entre instituciones y autoridad para decidir | | | |
| Facultades legales y gobernanza de datos | | | |
| Personal, presupuesto y capacidad operativa | | | |
| Alcance y evaluación del piloto | | | |

---

### 2.2 Dimensiones de la preparación

Para cada área, conversen sobre la pregunta, la evidencia disponible y lo que todavía falta.

#### Dimensión 1: claridad del problema

¿Hay una falla del servicio bien definida que la reforma digital atendería? Las instituciones están listas en esta dimensión cuando el cuello de botella está documentado y se entiende, la población afectada está claramente definida, las instituciones coinciden en cuál es el problema central y se conocen los indicadores de línea base.

Las señales de alerta incluyen metas vagas como "modernizar el sistema" o desacuerdo sobre qué es lo que está fallando. Si esta dimensión es débil, el primer paso es un diagnóstico enfocado: mapear el recorrido del servicio, identificar los puntos de fricción y establecer indicadores de línea base.

> **Ejemplo: acceso a servicios de salud en el barrio**
>
> **AUTOR P02 — Las cifras no están verificadas. Confirmar su fuente o marcarlas como ilustrativas.** [Resolver P02](open-questions.md#q02).
>
> **Mal planteado:** "Necesitamos un portal digital de acceso a la salud".
>
> **Bien planteado:** "Solo el 42 % de las personas migrantes recién llegadas completa una consulta de atención primaria dentro de los 60 días posteriores al registro inicial. El principal cuello de botella es la verificación del domicilio, que retrasa la confirmación de elegibilidad y la asignación de clínica".
>
> - Mediana del tiempo entre el registro inicial y la confirmación de elegibilidad en salud: 18 días
> - Al 37 % de los solicitantes se les pide volver a presentar comprobante de domicilio
> - El 22 % abandona después de la solicitud de documentos
>
> Meta de la reforma: reducir en 50 % el retraso relacionado con documentos en 6 meses. Es un problema del sistema; un "portal" no lo resuelve.

#### Dimensión 2: alineación institucional

¿Las instituciones involucradas están dispuestas y en condiciones de coordinarse? Estar listo requiere un patrocinador de alto nivel con autoridad para decidir; la participación de las áreas de migración, tecnología, jurídica y finanzas; una responsabilidad clara sobre la implementación, y disposición para establecer mecanismos legales de intercambio de datos.

Las señales de alerta incluyen decisiones tomadas en silos, una gobernanza poco clara o depender de los equipos de tecnología para sacar adelante la reforma por su cuenta.

> **Acuerden quién puede decidir**
>
> Asigna al proyecto un responsable con autoridad para resolver decisiones dentro de un alcance acordado. Registra qué decisiones todavía requieren aprobación de cada institución y cómo se escalarán los desacuerdos.

#### Dimensión 3: bases legales y de gobernanza de datos

¿Se puede compartir información de forma segura y legal? Estar listo requiere claridad sobre las facultades legales para recoger y compartir datos, salvaguardas de privacidad definidas, responsables de datos identificados y un entendimiento común de qué datos son necesarios y cuáles no.

Las señales de alerta incluyen dudas sobre la legalidad del intercambio de datos, intercambio informal de información por correo o en hojas de cálculo, o la falta de protocolos de datos documentados. La infraestructura digital sin bases de gobernanza genera riesgos.

#### Dimensión 4: capacidad operativa

¿Hay capacidad suficiente para diseñar, lanzar y gestionar un piloto? Estar listo incluye un equipo pequeño con las habilidades necesarias de servicio, diseño y tecnología y con tiempo dedicado; presupuesto para implementar el piloto; mecanismos de compra que permitan iterar, y un alcance realista en relación con el personal disponible.

Las señales de alerta incluyen personal sobrecargado, calendarios de compras que no se ajustan al trabajo propuesto o la expectativa de un lanzamiento inmediato en toda la ciudad. Elige un piloto que el personal y el presupuesto disponibles puedan sostener.

#### Dimensión 5: preparación para el piloto y la medición

¿Se puede probar la reforma antes de ampliarla? Estar listo requiere un alcance de piloto definido (90 a 180 días), indicadores de éxito claros, mecanismos para recoger la opinión de las personas usuarias y el compromiso de evaluar antes de ampliar.

Las señales de alerta incluyen presión para lanzar en todo el sistema de inmediato o la falta de resultados medibles. Acuerden cómo van a juzgar el piloto antes de que empiece.

---

### 2.3 Usa la evaluación para planear el siguiente paso

> **AUTOR P01 — Definir la regla de decisión sobre la preparación. ¿Qué temas sin resolver deben impedir que empiece un piloto, quién puede aceptar otros riesgos y qué evidencia se requiere?** [Resolver P01](open-questions.md#q01).

Registra las brechas y las acciones necesarias para cerrarlas. El número de áreas marcadas como listas no es, por sí solo, una autorización para avanzar. Usa los módulos correspondientes para investigar las brechas y luego completa la evaluación antes de comprometerte con un piloto.

El autor todavía tiene que definir la regla de aprobación. Mientras no se resuelva, este borrador no ofrece un umbral para decidir si se avanza o no.

---

# PARTE II: MÓDULOS CENTRALES DEL SISTEMA


---

<a id="module-3"></a>

## Módulo 3. Mejorar el registro inicial

En el registro inicial las personas entregan información por primera vez, presentan documentos y se enteran de si un servicio puede ayudarlas. Cuando cada institución repite estos pasos, solicitantes y personal pierden tiempo entregando y revisando la misma información. Empieza por identificar qué pasos generan trabajo evitable.

### 3.1 Fallas comunes en el registro inicial

Antes de rediseñar el registro inicial, las instituciones deben identificar cuáles de estas fallas están presentes.

#### 1. Varios puntos de entrada sin coordinación

Cada institución tiene sus propios formularios de registro e identificadores. La información recogida en un punto de entrada no es visible en otro. Ejemplo: una persona migrante se inscribe para recibir asistencia alimentaria en un portal municipal y luego tiene que hacer otro registro para recibir apoyo legal en una ONG aliada.

#### 2. Se pide más información de la necesaria

Los formularios de registro suelen pedir más datos de los necesarios, lo que alarga el procesamiento y desanima a completarlos. Ejemplo: un formulario de colocación laboral exige un historial de vivienda detallado que no tiene relación con la elegibilidad para el empleo.

#### 3. Verificación manual de documentos

Los documentos se entregan en papel o por correo. La verificación se hace a mano y de forma desigual. Ejemplo: el personal manda mensajes de WhatsApp o correos para confirmar la situación de los documentos entre áreas.

#### 4. Sin un identificador permanente

Las personas reciben identificadores distintos en cada programa, lo que dificulta el seguimiento entre servicios. Ejemplo: el número de un programa de empleo no se vincula con el registro inicial que usa el programa de vivienda.

Estos problemas pueden retrasar el acceso antes de que la persona llegue siquiera al servicio.

---

### 3.2 Cómo se ve un registro inicial modernizado

Mejorar el registro inicial significa acordar qué información recoger, cómo verificarla y cómo pueden usarla las instituciones participantes. Las decisiones principales incluyen:

- Un conjunto acordado de campos y definiciones entre las instituciones participantes.
- Una definición clara de la información mínima requerida.
- Opciones de envío digital que reduzcan la captura repetida de datos.
- Procesos seguros para subir y verificar documentos.
- Un número de referencia que acompañe a la persona o al registro a lo largo del tiempo; especifica a cuál de los dos identifica y cómo se pueden corregir errores.
- Reglas definidas para el intercambio legal de datos.

En la práctica, esto puede ir desde un portal de registro compartido entre áreas municipales, a un sistema de registro coordinado entre la ciudad y ONG aliadas, hasta una capa digital de prerregistro que alimente los sistemas existentes. El diseño debe reflejar las facultades y la capacidad locales.

---

### 3.3 Caso de estudio: reforma coordinada del registro inicial

> **AUTOR P03 — Identificar la ciudad, las fechas, las fuentes y el estado del caso de registro inicial. Confirmar los resultados reportados antes de publicar; las notas del diagrama se refieren a la Ciudad de México.** [Resolver P03](open-questions.md#q03).

**Contexto:** antes de la reforma, los servicios para personas migrantes se prestaban a través de varias dependencias municipales y organizaciones aliadas. Cada una tenía su propio formulario de registro y su propio sistema interno de seguimiento. La dirección identificó tres problemas recurrentes: la entrega repetida de documentos, los retrasos causados por la verificación cruzada manual y la imposibilidad de medir el paso del registro inicial al apoyo para el empleo.

En lugar de lanzar una reforma amplia de identidad, la ciudad empezó por rediseñar el registro inicial para una sola ruta de servicio: el acceso al empleo.

**Intervención:** el piloto se centró en:
1. Crear un modelo de datos de registro compartido para las instituciones participantes.
2. Definir la información mínima que el servicio necesita al ingreso.
3. Permitir subir documentos en formato digital desde el registro inicial.
4. Asignar un identificador local permanente que se pudiera usar en todas las áreas participantes.
5. Establecer reglas claras de gobernanza sobre quién puede ver qué datos.

La reforma no reemplazó de inmediato los sistemas existentes. La capa de registro alimentaba con datos estructurados los sistemas que ya estaban en uso.

**Flujo del servicio (antes y después)**

Antes: la persona migrante llena un registro en papel en la oficina de empleo → después hace otro registro en desarrollo social → los documentos se verifican a mano por correo → no hay un identificador compartido entre programas.

Después: la persona migrante llena un formulario de registro único → sube sus documentos una sola vez → se crea un identificador permanente → las instituciones participantes consultan el registro según permisos definidos.

> **DIAGRAMA PENDIENTE — Ruta del servicio en la Ciudad de México.** Hay un diagrama anterior en la página 64 del PDF de comentarios que se entregó. Repite un paso de documentación. Confirmar la secuencia y los nombres de las instituciones antes de integrarlo. [Resolver P09](open-questions.md#q09).

**Resultados reportados en el borrador entregado, pendientes de P03:** dentro del alcance del piloto, la ciudad observó menos captura duplicada de datos, menor tiempo de procesamiento del registro, menos intercambios para verificar a mano y mejor visibilidad sobre las inscripciones al programa de empleo. El piloto también puso sobre la mesa preguntas de gobernanza que hubo que aclarar antes de ampliar.

---

### 3.4 Preguntas que deja el caso

¿Qué servicio se podría mejorar primero? ¿Qué información se puede quitar del registro inicial? ¿Qué acuerdos entre instituciones deben existir? ¿Qué evidencia mostraría que el cambio redujo el trabajo para solicitantes o personal?

Confirma la evidencia del caso en P03 antes de presentar esto como lecciones demostradas.

---

### 3.5 Marco de decisión: ¿conviene empezar por el registro inicial?

Usa estas preguntas como guía:

- ¿Las personas migrantes entregan actualmente la misma información varias veces?
- ¿Hay varios identificadores en distintos programas?
- ¿Es común conciliar documentos a mano?
- ¿Los datos de registro están incompletos o son inconsistentes entre instituciones?
- ¿El registro inicial retrasa los servicios posteriores?

Si la mayoría de las respuestas es sí, el registro inicial puede ser un buen punto de partida. Si el principal cuello de botella está en la aprobación de políticas o en la revisión legal, y no en la captura de información, reformar el registro inicial no basta para resolverlo.

---

### 3.6 Consideraciones para la implementación

**Preguntas de gobernanza:** ¿quién es dueño del sistema de registro? ¿Qué instituciones deben participar? ¿Qué datos son obligatorios y cuáles opcionales? ¿Qué datos se pueden compartir y en qué condiciones?

**Consideraciones técnicas:** ¿el registro se integra con los sistemas de gestión de casos existentes? ¿Hay una estrategia de identificador único? ¿Cómo se almacenarán y protegerán los documentos que se suban? ¿El sistema puede funcionar con poca conectividad?

**Consideraciones de experiencia de usuario:** ¿el proceso de registro está disponible en varios idiomas? ¿Funciona bien en el celular? ¿Las personas pueden guardar su avance? ¿Hay acompañamiento para quienes tienen pocas habilidades digitales?

Es preferible el rediseño más sencillo que reduzca la duplicación a un sistema muy complejo que intente abarcar demasiado.

> **DIAGRAMA PENDIENTE — Estados del caso.** Hay un diagrama anterior en la página 65 del PDF de comentarios que se entregó. Confirmar la relación entre la selección para el piloto, la elegibilidad para el servicio y el cierre del caso. [Resolver P09](open-questions.md#q09).

---

### 3.7 Planea un piloto de registro inicial

Elige una ruta de servicio y un número limitado de instituciones. Acuerden pocos indicadores, como el tiempo para completar el registro, las solicitudes repetidas de documentos y las derivaciones exitosas. Define la duración según el ciclo del servicio y el tiempo que se necesita para observar resultados; 90 a 180 días es un rango de ejemplo para planear, no un requisito. Recoge la opinión de solicitantes y personal durante todo el piloto.

---

### 3.8 Considera los riesgos

Un registro compartido puede crear nuevos riesgos: más acceso a información sensible, errores que se propagan entre instituciones o formularios que no se ajustan al trabajo de una organización aliada. Acuerden límites de acceso, procedimientos de corrección y responsabilidades antes de compartir registros. Prueba cómo funciona el servicio para personas con poca conectividad o que no tienen los documentos que normalmente se piden.

---

### 3.9 Conecta el registro inicial con el seguimiento

Usa el Módulo 4 para decidir cómo dará seguimiento el personal a las derivaciones, las decisiones y el siguiente paso después del registro.

---

<a id="module-4"></a>

## Módulo 4. Elegir y sostener un sistema de gestión de casos

Un sistema de gestión de casos ayuda al personal a responder tres preguntas: ¿a quién atendimos?, ¿qué le dimos? y ¿qué debe pasar después? Debe servir para el trabajo diario con los casos y producir registros en los que la organización pueda confiar. Elige un enfoque que el equipo pueda usar, mantener y adaptar.

### 4.1 Por qué se necesitan sistemas de gestión de casos

Toda organización que presta servicios u otorga beneficios tiene que poder responder tres preguntas: ¿a quién atendimos?, ¿qué le dimos? y ¿qué debe pasar después?

Son preguntas operativas, pero también de rendición de cuentas. Se espera que los gobiernos y las ONG demuestren que los recursos se usaron de manera adecuada y que las decisiones se tomaron con justicia. Sin un sistema estructurado, ese registro queda incompleto, disperso o se reconstruye después de los hechos.

La mayoría de los casos no son trámites de una sola vez. Un caso migratorio por sí solo puede incluir registro inicial, revisión de elegibilidad, recopilación de documentos, entrevistas, resolución, apelación y apoyo posterior, y cada etapa la puede atender una persona distinta, a veces en otra institución. Sin un sistema compartido, la información queda repartida entre correos, hojas de cálculo, carpetas compartidas y notas informales.

Las herramientas informales pueden cumplir estas funciones a pequeña escala, pero dejan de funcionar cuando crecen el volumen y la complejidad. En los servicios para personas migrantes en particular, los casos suelen involucrar a varias instituciones y extenderse por mucho tiempo. Lo que está en juego en la rendición de cuentas es mayor: un registro faltante puede marcar la diferencia entre que alguien obtenga a tiempo una situación migratoria, un beneficio o protección legal, o que no lo obtenga nunca.

---

### 4.2 Fallas comunes

Aun cuando existe un sistema de gestión de casos, los sistemas de servicios para personas migrantes suelen fallar de maneras reconocibles.

**Falla 1: fragmentación entre instituciones.** Cada institución desarrolla o compra su propio sistema. No hay un identificador compartido, ni un registro compartido, ni una forma acordada de intercambiar datos. La misma persona aparece en varias bases de datos con números distintos.

**Falla 2: procesos en papel o híbridos.** El sistema oficial existe, pero el trabajo real se hace en expedientes en papel, cadenas de correos y hojas de cálculo no oficiales. El personal usa el sistema formal para reportar, no como herramienta de trabajo.

**Falla 3: dependencia de unas pocas personas.** Unas cuantas personas que gestionan casos concentran el conocimiento de cómo funciona el sistema. Cuando se van, ese conocimiento se va con ellas.

**Falla 4: los reportes no coinciden con la realidad.** La dirección saca reportes del sistema y el personal de primera línea insiste en que las cifras están mal. El sistema registra lo que se capturó, pero lo capturado no refleja lo que pasó.

**Falla 5: brecha entre el piloto y la operación.** Un sistema nuevo se prueba con un equipo pequeño y con acompañamiento directo del proveedor. Funciona bien. El despliegue al resto de la organización fracasa porque los procesos generales no coinciden, la capacitación es escasa y el proveedor no puede dar soporte a esa escala.

**Falla 6: diseño pensado para cumplir requisitos.** El sistema se construye en torno a lo que piden auditores y donantes, no a lo que realmente hace el personal que gestiona casos. Los campos se multiplican. El personal de primera línea pasa más tiempo capturando datos que ayudando a las personas.

---

### 4.3 Compara las opciones

Estos enfoques se traslapan. Un producto puede ser de código abierto, tener soporte comercial y ofrecerse como servicio alojado. Compara el arreglo de operación además del software.

| Enfoque | Cuándo puede convenir | Qué revisar |
|---|---|---|
| Hojas de cálculo estructuradas o registros simples | Pocos casos y un proceso que todavía está cambiando | Controles de acceso, historial confiable, respaldos, traspaso y cuándo pasar a otro sistema |
| Plataforma configurable existente | Procesos establecidos y un equipo capaz de mantener la configuración | Ajuste al trabajo con casos, costos continuos, opciones de exportación y dependencia del socio implementador |
| Plataforma de código abierto | Un producto adecuado y un esquema de soporte sostenible | Términos de la licencia, mantenimiento, alojamiento, costos de implementación y experiencia disponible |
| Desarrollo a la medida | Necesidades importantes que los productos existentes no cubren | Responsabilidad de largo plazo sobre el producto, capacidad de ingeniería, financiamiento para mantenimiento y plan de salida |
| Combinación de sistemas | Distintos servicios necesitan distintas herramientas | Responsabilidad clara sobre el registro de referencia y sobre mantener la información consistente |

#### Herramientas de código abierto para revisar

Estos proyectos consolidados ofrecen ejemplos útiles de protección humanitaria, salud pública y servicios sin fines de lucro. Cada uno parte de un tipo de trabajo distinto. Usa la tabla para identificar candidatos que valga la pena revisar a fondo y luego pruébalos con los casos reales de tu equipo.

| Herramienta | Para qué se usa | Qué revisar para tu servicio |
|---|---|---|
| [Primero](https://www.primero.org/) | Gestión de casos de protección, incluidos los servicios de protección infantil y de violencia de género; permite evaluación, plan de caso, derivaciones y cierre. | Si sus procesos de protección se ajustan al servicio, qué configuración y soporte se necesitan y cómo funcionará el acceso a registros sensibles. Confirma las condiciones de acceso para la configuración prevista. |
| [DHIS2 Tracker](https://dhis2.org/tracker/) | Registros individuales y seguimiento en el tiempo, muy usado en programas de salud; permite captura de datos por etapas, citas y reportes. | Si sus etapas de programa representan tu trabajo con casos, cómo manejará el personal las excepciones y qué configuración y apoyo de implementación se necesitan. |
| [CiviCRM con CiviCase](https://docs.civicrm.org/user/en/latest/case-management/what-is-civicase/) | CiviCRM gestiona contactos para organizaciones sin fines de lucro y cívicas. CiviCase agrega actividades vinculadas, roles en el caso y seguimiento en torno a esos contactos. | Si los casos basados en contactos se ajustan al servicio, cómo funcionarán los permisos y las derivaciones y qué configuración o extensiones adicionales se necesitan. |

Código abierto significa que el software está disponible bajo una licencia que permite usarlo, estudiarlo, modificarlo y redistribuirlo según sus términos. El alojamiento, la configuración, la capacitación y el mantenimiento siguen necesitando recursos. Consulta la [información de licencia de Primero](https://www.primero.org/technology), la [descripción de DHIS2](https://dhis2.org/tracker/) y la [información de licencia de CiviCRM](https://civicrm.org/about). Algunas configuraciones especializadas pueden tener condiciones de acceso aparte.

**Compáralas con el mismo caso:** pide a cada equipo o proveedor que muestre el registro inicial, la evaluación, una derivación, una corrección y el cierre del caso con registros de prueba. Anota qué se resuelve con configuración, qué requiere código nuevo y quién lo mantendría. Usa esos hallazgos en las secciones 4.4 a 4.8 para evaluar el ajuste, la sostenibilidad y la compra.

---

### 4.4 Ajusta el sistema al trabajo con casos

El trabajo con casos implica circunstancias que cambian, excepciones y criterio profesional. Al evaluar un sistema, revisa cómo maneja estas tensiones.

**Tensión 1: registros consistentes y trabajo flexible.** El personal necesita campos y procesos comunes, pero los casos no siempre siguen una secuencia fija. Prueba cómo maneja el sistema las excepciones. Evita agregar campos y reglas que compliquen el trabajo rutinario sin mejorar el registro.

**Tensión 2: procesos poco claros y cambiantes.** Un sistema de gestión de casos exige responder preguntas que muchas organizaciones nunca han resuelto formalmente: ¿qué es un "caso"? ¿Cuándo se abre? ¿Cuándo se cierra? ¿Quién es responsable cuando abarca varios equipos o instituciones? Muchas organizaciones no tienen procesos estables y bien definidos. A medida que cambian las políticas y rota el personal, el sistema se reconstruye una y otra vez sobre terreno movedizo.

**Tensión 3: complejidad frente a facilidad de uso.** Reflejar la complejidad del trabajo con casos exige más campos, más reglas y más puntos de decisión. Pero cuanto más completo es un sistema, más difícil es de usar. Un sistema más sencillo puede ser más fácil de usar, aunque registre menos detalle. Prueba cuánto detalle necesita el personal para hacer bien su trabajo. Decide qué datos son necesarios para el servicio y prueba el diseño con el personal.

**Tensión 4: incentivos desalineados.** Los sistemas de gestión de casos sirven a personas usuarias con prioridades que compiten entre sí. La dirección necesita datos estructurados para supervisar y decidir; el personal de primera línea necesita rapidez y flexibilidad. Los sistemas que privilegian a uno suelen perjudicar al otro, lo que lleva a una adopción parcial y a un uso irregular.

**Tensión 5: soluciones improvisadas.** El personal puede necesitar formas de resolver tareas que el sistema no contempla, y desarrolla herramientas paralelas y procesos informales para cubrir los huecos de usabilidad o funcionalidad. Saberlo de antemano cambia la pregunta de diseño. En lugar de preguntar "¿cómo construimos un sistema que elimine las soluciones improvisadas?", la pregunta más útil es "¿qué soluciones improvisadas podemos aceptar y cuáles van a socavar el propósito central del sistema?".

**Revisa el ajuste con el tiempo.** Pregunta al personal de primera línea en qué momentos el sistema lo frena o representa mal un caso. Revisa esos problemas con la persona responsable de la configuración y las prioridades. La compra puede reducir algunos riesgos, pero el servicio seguirá necesitando gestión continua.

---

### 4.5 Acuerden los registros y el intercambio de datos

Un modelo de datos es la estructura de los registros que guarda un sistema. Acuerden qué representa un caso: una persona, un episodio de apoyo o un asunto legal o administrativo. Una persona puede tener varios casos, y un caso puede involucrar a un hogar. Mantén claras esas relaciones.

Decide cómo identificará el personal los registros, cómo manejará posibles duplicados y cómo corregirá errores. Un número de referencia local no prueba la identidad legal. Las personas que no tienen un documento nacional de identidad necesitan una vía adecuada para entrar al servicio.

Antes de conectar instituciones, acuerden el propósito de cada intercambio, la información mínima necesaria, quién puede usarla y cuánto tiempo se conservará. Vincular información de vivienda, salud, empleo y migración puede crear riesgos mayores que los de cada registro por separado. El consentimiento y las demás bases legales deben evaluarse según el contexto local; necesitar un servicio puede limitar la capacidad de una persona para negarse.

Pide al equipo técnico que explique las opciones y sus costos en función de las necesidades del servicio. Las consideraciones detalladas sobre intercambio y vinculación de registros están en el [Anexo A1](technical-appendix.md#a1).

---

### 4.6 Riesgos de sostenibilidad y mantenimiento a largo plazo

Muchas inversiones digitales se evalúan por su costo inicial y por la calidad de la implementación en el corto plazo. La pregunta más difícil, si el sistema se podrá sostener y adaptar con el tiempo, muchas veces no se hace hasta que aparecen los problemas.

**Costo total de propiedad.** El costo de un sistema de gestión de casos no es su licencia ni el presupuesto inicial de implementación. Es el costo total de mantenerlo funcionando durante su vida útil: infraestructura y alojamiento, configuración y mantenimiento continuos, tiempo del personal para operarlo y administrarlo, capacitación de personal nuevo, soporte a usuarios, actualizaciones de seguridad y, eventualmente, los costos de migrar a otro sistema. Incluye estos costos al comparar opciones. Una inversión responsable empieza con una estimación realista del costo total de propiedad para la vida útil esperada; cinco años puede ser un periodo útil de comparación.

**Riesgo de depender de personas clave.** En muchas organizaciones, el conocimiento de cómo funciona el sistema está en una o dos personas. Cuando se van, ese conocimiento se va con ellas. Para manejarlo hace falta documentar las decisiones de configuración y sus razones, capacitar al menos a dos personas en la administración del sistema y planear explícitamente la sucesión en los puestos técnicos. La documentación que se pospone "hasta que las cosas se calmen" casi nunca se escribe. Integrarla al flujo de trabajo, como requisito de cada cambio de configuración, aumenta la probabilidad de que se mantenga.

**Dependencia del proveedor.** Las organizaciones que adoptan plataformas comerciales se vuelven dependientes de cuatro maneras: dependencia de datos (datos guardados en formatos difíciles de exportar), dependencia de API e integraciones (otros sistemas construidos para conectarse a interfaces específicas del proveedor), dependencia de habilidades (personal capacitado solo en la plataforma de un proveedor) y dependencia contractual (condiciones que hacen costoso salir). El objetivo es manejarlas de forma explícita: exigir que los datos se puedan exportar en un formato estándar, documentar las integraciones, asegurar que el personal interno pueda hacer la administración rutinaria por su cuenta y negociar una salida clara.

**Cuando la política y el sistema se desfasan.** Los sistemas de gestión de casos incorporan la política vigente cuando se construyen. Cuando la política cambia, como inevitablemente ocurre, el sistema puede quedarse atrás. El personal sigue usándolo de formas que reflejan la política anterior y produce datos erróneos o imposibles de interpretar. Manejar este desfase exige tratar el sistema como una herramienta operativa viva y no como una implementación terminada. Todo cambio en la política de un programa debe activar una revisión explícita de si hay que actualizar el sistema.

---

### 4.7 Guía para decidir: cómo elegir un enfoque

No hay un enfoque de gestión de casos que sirva para todos. Los siguientes escenarios y preguntas transversales apoyan una decisión estructurada.

**Escenario 1: organización pequeña o programa en etapa inicial.** Pocos casos, un equipo pequeño, recursos técnicos limitados y procesos que todavía están cambiando. El esfuerzo de implementar una plataforma comercial puede ser mayor que sus beneficios. Un sistema bien estructurado en hojas de cálculo puede servir en este contexto, siempre que la organización sea honesta sobre sus limitaciones y tenga un plan para cuando ya no alcance. Si el software es adecuado, una plataforma configurable puede dar más estructura; evalúa los controles de acceso, el soporte y los costos continuos. La pregunta clave: si una persona clave del equipo se fuera mañana, ¿alguien más podría hacerse cargo de los casos usando solo los registros de este sistema?

**Escenario 2: institución mediana con programas definidos.** Procesos establecidos, varias personas en el equipo y obligaciones de reporte. Una plataforma comercial lista para usar puede ser adecuada. La decisión depende menos de las funciones que del ajuste: si el modelo de datos de la plataforma puede reflejar los procesos reales sin demasiada personalización y si la organización tiene capacidad para mantenerla y adaptarla. Vale la pena evaluar plataformas de código abierto adecuadas si hay capacidad técnica para implementarlas y mantenerlas. La pregunta clave: ¿la organización tiene al menos una persona con el tiempo, la autoridad y la capacidad técnica para hacerse responsable de este sistema durante los próximos tres a cinco años?

**Escenario 3: institución de gobierno que necesita integración.** Los requisitos de integración deben pesar tanto como las funciones de gestión de casos al elegir un sistema. Una plataforma que maneja bien los procesos internos pero no se conecta de forma confiable con otros sistemas no resolverá el problema de coordinación. Las preguntas de gobernanza de datos y de facultades legales deben resolverse antes de elegir el sistema, no después. La pregunta clave: ¿los convenios de intercambio de datos y las facultades legales para la integración están confirmados por escrito?

**Escenario 4: consorcio de varias instituciones.** La prestación conjunta requiere acuerdos sobre responsabilidades además de tecnología. Un consorcio necesita ponerse de acuerdo no solo en qué sistema usar, sino también en quién es dueño de los datos, quién puede ver qué y cómo se decide cuando las instituciones no coinciden. La pregunta clave: ¿hay una entidad designada con autoridad para tomar decisiones vinculantes sobre el sistema en nombre de todos los participantes?

**Siete preguntas transversales:**
1. ¿Qué problema resuelve realmente el sistema?
2. ¿Cuál es la información mínima que necesita el servicio?
3. ¿Quién será responsable de este sistema a lo largo del tiempo?
4. ¿Cómo será la migración desde lo que hay hoy?
5. ¿Cómo manejará el sistema las excepciones?
6. ¿Qué haremos cuando el sistema se equivoque?
7. ¿La organización está lista para la gestión del cambio que esto exige?

---

### 4.8 Compras y riesgos con proveedores

**Solicitud de propuestas.** Una solicitud de propuestas pide a los proveedores que expliquen cómo atenderían una necesidad definida. Describe el problema del servicio, las personas usuarias, las restricciones y los resultados esperados. Pide a los proveedores que demuestren una tarea realista, incluidas excepciones como una conexión interrumpida o un documento faltante. Solicita referencias de trabajos similares, opciones de exportación de datos, planes de implementación y soporte, y una estimación de costos que cubra el mismo periodo para todos los participantes.

**Condiciones del contrato que hay que revisar.** Confirma los derechos de la organización para acceder a sus datos y exportarlos, la propiedad o derechos suficientes de uso sobre el trabajo encargado, la documentación y la transferencia de conocimiento, las condiciones de salida, las responsabilidades de seguridad, las expectativas de soporte y la base para cambios de precio. Distingue el código encargado de cero del producto que el proveedor ya tenía. El personal de compras y el jurídico deben establecer condiciones permitidas y exigibles en el marco local.

**Evaluación de proveedores.** Evalúa al equipo de implementación propuesto además de la plataforma. Pregunta a los clientes de referencia qué salió mal, cómo respondió el proveedor y cómo se da soporte al servicio hoy. Confirma quién hará el trabajo y cómo puede seguir operando la organización si cambia ese socio.

**Socios implementadores.** La mayoría de las plataformas comerciales las implementan terceros. Un buen socio implementador entiende tanto la dimensión técnica como la operativa del despliegue. Señales de alerta: equipos que pasan de inmediato a configurar sin terminar la investigación con usuarios; firmas sin experiencia en gobierno o en servicios sociales; propuestas que tratan la capacitación como un evento único en el lanzamiento, y modelos de trabajo que crean los mismos riesgos de dependencia de personas clave y de proveedor que el propio proveedor.

---

### 4.9 Lista de verificación de preparación

En cada fila, anota **No listo**, **Parcialmente listo** o **Listo**, con evidencia y una persona responsable de la acción en tu copia de trabajo. Son preguntas para conversar, no una aprobación con puntaje.

Completa para cada dimensión: No listo / Parcialmente listo / Listo. Revisa los temas sin resolver con quien corresponda decidir antes de que empiece la compra.

| Dimensión | Indicadores de preparación | Estado |
|---|---|---|
| Diagnóstico | Problema principal documentado y acordado; existen indicadores de línea base; procesos actuales mapeados, incluidas las soluciones improvisadas | — |
| Madurez de los procesos | Los procesos centrales son lo bastante estables para traducirse en el diseño de un sistema; excepciones y casos límite catalogados; personal de primera línea involucrado en el mapeo | — |
| Capacidad | Al menos una persona identificada como responsable del sistema a lo largo del tiempo; tiempo y capacidad técnica suficientes; recursos de capacitación planeados | — |
| Datos e integración | Conjunto mínimo de datos definido; facultades legales para recoger datos confirmadas; requisitos de integración identificados y evaluados | — |
| Compras | Solicitud de propuestas organizada en torno a resultados y restricciones; costo total de operación estimado a 5 años; portabilidad de datos y derechos de salida revisados por el área jurídica | — |
| Adopción | Existe un plan de gestión del cambio; mecanismos definidos para recibir opiniones continuas del personal de primera línea; proceso de actualización del sistema asignado a una persona con nombre | — |
| Sostenibilidad | Financiamiento operativo recurrente identificado; dependencia del proveedor evaluada en sus cuatro dimensiones; riesgo de personas clave atendido con documentación y capacitación cruzada | — |

---
---

# PARTE III: MÉTODOS PARA CONSTRUIR SISTEMAS QUE FUNCIONEN


---

<a id="module-5"></a>

## Módulo 5. Hacer un piloto y aprender de él

Un piloto es una prueba limitada para ensayar un enfoque antes de asumir un compromiso mayor. Trabajar de forma ágil significa entregar en pequeños incrementos, aprender del uso real y revisar las prioridades. Este módulo ofrece un calendario de piloto de ejemplo que los equipos pueden adaptar a su servicio y a sus reglas de compra.

### 5.1 Usa ciclos cortos para poner a prueba los supuestos

Los proyectos largos pueden entregar un software que cumple una especificación vieja pero ya no se ajusta al servicio. Los ciclos cortos permiten al equipo comprobar antes lo que cree entender, mostrar cambios que funcionan y ajustar prioridades a medida que aprende.

Esto sigue requiriendo un problema claro, un responsable, financiamiento y acuerdo sobre quién puede aprobar cambios. El Módulo 7 aborda esas responsabilidades.

---

### 5.2 Explica el método de trabajo

Acuerden unas pocas prácticas: entregar cambios pequeños y utilizables, involucrar a solicitantes y personal de primera línea, revisar los planes cuando cambia la evidencia y revisar cómo trabaja el equipo.

El **backlog** es una lista priorizada de trabajo. Un **sprint** es un periodo de trabajo corto y fijo. En la **revisión** se examina el resultado con personas usuarias y actores clave; en la **retrospectiva** se identifican mejoras en la forma de trabajar del equipo.

Scrum organiza el trabajo en sprints de un mes o menos. Kanban organiza un flujo continuo de trabajo y limita cuántas tareas están en curso al mismo tiempo. Un equipo puede trabajar en ciclos cortos sin afirmar que sigue cada elemento de Scrum. Consulta la [Guía de Scrum](https://scrumguides.org/scrum-guide.html) para conocer el marco completo.

---

### 5.3 Adaptar lo ágil a las restricciones del sector público

**Reglas de compra.** Tanto los contratos a precio fijo como los de tiempo y materiales pueden servir para trabajar de forma ágil, según cómo se manejen el alcance, el riesgo y los cambios. Trabaja con el personal de compras para elegir un esquema legal con puntos de revisión claros y controles de gasto. La guía británica [Contracting for Agile](https://assets.publishing.service.gov.uk/media/648c3c98103ca6001303a097/Contracting_for_Agile_Guidance_Note.pdf) analiza varios modelos de precio; es una referencia y no sustituye las reglas locales.

**Restricción 2: tiempos políticos.** Las prioridades de cada administración cambian. Los ciclos presupuestales imponen puntos de decisión anuales. Adaptaciones prácticas: presentar la entrega incremental como un activo político (un sistema que hoy atiende a 200 personas es más defendible que uno prometido para atender a 10,000 dentro de tres años); identificar un logro visible en los primeros 90 días; alinear las revisiones de sprint con los ciclos de informes políticos.

**Restricción 3: rendición de cuentas y auditoría.** Adaptaciones prácticas: producir la documentación como parte del trabajo y no como una actividad aparte; abrir las revisiones de sprint a quienes supervisan; definir antes de empezar el proyecto cómo se verá la rendición de cuentas en un contexto ágil.

**Trabajo que depende de otras instituciones.** Identifica las aprobaciones, la información y los cambios que se necesitan de los aliados antes de que empiece el piloto. Asigna a alguien para dar seguimiento a cada dependencia. Cuando sea posible, prueba el servicio propuesto sin esperar a que todas las conexiones estén listas, con datos de prueba seguros y una prueba claramente acotada.

**Riesgo operativo.** Acuerden las salvaguardas y la evidencia que se necesitan antes de que las personas usen el servicio modificado. Empieza con un alcance manejable, prueba las tareas críticas y decide cómo restablecer el servicio si un cambio falla. La implementación técnica se trata en el anexo.

---

### 5.4 Diseñar un piloto de 90 días

El siguiente calendario de 13 semanas es un ejemplo de un piloto de unos 90 días. Adáptalo al ciclo del servicio, a las aprobaciones y al tiempo que se necesita para observar resultados. Acuerden el problema y el resultado esperado, y luego investiguen y prueben el enfoque propuesto.

**Fase 1: antes del piloto (semanas 1 y 2).** Define el problema con claridad en un párrafo. Elige el alcance del piloto (un solo proceso). Arma el equipo con un responsable de producto que tenga autoridad para decidir. Establece indicadores de línea base antes de cambiar nada. Acuerda con el equipo técnico cómo se harán las pruebas y las publicaciones de forma segura.

**Fase 2: descubrimiento (semanas 3 y 4).** Haz entrevistas rápidas con 5 a 10 personas usuarias. Mapea el recorrido actual del servicio. Identifica un cambio que probablemente resuelva el obstáculo principal. Escribe la primera lista de trabajo como historias de usuario, es decir, descripciones breves de una necesidad: "Como gestora de casos, necesito ver el registro inicial anterior de una persona migrante para no pedirle que vuelva a entregar documentos".

**Fase 3: construir y aprender (semanas 5 a 10).** Tres sprints de dos semanas, cada uno con planeación, desarrollo y pruebas, revisión (demostración en vivo del software funcionando) y retrospectiva. Prueba con personas usuarias reales al menos una vez por sprint.

**Fase 4: evaluación (semanas 11 a 13).** Usa las preguntas y el marco de decisión del Módulo 8. Compara los resultados con la línea base, verifica si las personas pueden usar el servicio y evalúa el personal, el financiamiento y los riesgos operativos antes de decidir qué sigue.

> **Ejemplo de borrador: piloto de registro migratorio. Evidencia pendiente de P04**
>
> **AUTOR P04 — Confirmar si se trata de un piloto real o de un ejemplo didáctico. Las cifras de abajo no se han verificado.** [Resolver P04](open-questions.md#q04).
>
> Problema: a las personas migrantes recién llegadas que solicitan apoyo de vivienda de emergencia se les pide volver a presentar el comprobante de domicilio que ya entregaron en el registro inicial, lo que agrega en promedio 11 días a la determinación de elegibilidad. El 34 % de los solicitantes abandona el trámite después de la solicitud de reenvío.
>
> Alcance del piloto: un único mecanismo de intercambio de datos entre el sistema de registro de la ciudad y el programa de apoyo de vivienda, para que el equipo de vivienda pueda ver los comprobantes de domicilio ya entregados.
>
> Descubrimiento (fase 2): las entrevistas con 6 personas que gestionan casos revelaron que el requisito de reenvío existía porque el personal no tenía una forma confiable de consultar el registro inicial, no porque la política exigiera volver a verificar. La solución era de proceso y de acceso, no de política.
>
> Producto (fase 3): un visor de documentos compartido integrado al flujo de registro de vivienda, construido en tres sprints de dos semanas.
>
> Resultados (fase 4): el tiempo promedio de procesamiento bajó de 18 a 7 días. La tasa de reenvío bajó de 71 % a 12 %. Satisfacción del personal: 4.2/5.

---

### 5.5 Organizar equipos multidisciplinarios

**Roles centrales:**
- Responsable de producto (product owner): administra el backlog, fija prioridades y decide qué construye el equipo. Debe tener autoridad para decidir; no es un rol consultivo.
- Líder de entrega / Scrum master: organiza las reuniones de planeación y revisión, resuelve obstáculos y coordina con otros equipos.
- Diseño e investigación: se encargan de la investigación con usuarios, el mapeo del recorrido del servicio y el diseño de interfaces. Coordinan la investigación y el diseño con el desarrollo para que los hallazgos orienten el trabajo que viene.
- Ingeniería: se encarga de construir, probar y desplegar el software. Debe estar integrada al equipo, no operar como un brazo de entrega separado.
- Especialista en la materia / voz operativa: una persona del equipo operativo que sabe cómo funciona el sistema en la realidad. Debe formar parte del equipo o estar muy cerca de él.

**Organización del equipo.** Da a las personas del equipo tiempo acordado y prioridades claras. Define qué decisiones puede tomar el equipo, integra a los proveedores en la forma de trabajo y mantén el grupo lo bastante pequeño para coordinarse. Ajusta su tamaño y sus habilidades al trabajo.

**Líneas de reporte.** Los equipos de gobierno pueden enfrentar un reto práctico: las personas que necesitan estar en el equipo suelen depender de instituciones distintas. Un patrocinador de alto nivel debe tener autoridad para asignar el tiempo de esas personas al proyecto y para resolver conflictos cuando los incentivos institucionales jalan en direcciones distintas.

---

### 5.6 Definir resultados medibles

**Productos frente a resultados:**

Estos son ejemplos de indicadores, no resultados reportados de un proyecto. Los ejemplos numéricos siguen sujetos a la [pregunta P02](open-questions.md#q02).

| Producto (lo que entrega el equipo) | Resultado (lo que cambia para las personas usuarias) |
|---|---|
| Se lanzó un nuevo portal de registro | El tiempo promedio de procesamiento del registro bajó de 14 a 5 días |
| Se integraron los sistemas de dos instituciones | El personal ya no pide a las personas migrantes volver a entregar documentos que ya están en el expediente |
| Se publicó un formulario adaptado al celular | La tasa de formularios completados subió de 48 % a 74 % entre quienes solo usan teléfono inteligente |

**Tres tipos de indicadores:**
- Indicador principal: la medida central de la mejora buscada, comparada con una línea base e interpretada junto con otros factores que pueden influir en los resultados.
- Indicadores de salvaguarda: señales de que la mejora principal se logró a un costo inaceptable. Se definen por adelantado, antes de conocer los resultados.
- Indicadores de adopción: señales de si el sistema se usa como se esperaba. Si el personal lo evita, investiga por qué.

Un buen indicador de resultado es lo bastante claro para saber si ocurrió la mejora buscada, se puede medir con las herramientas disponibles, está ligado a una línea base y se revisa con la frecuencia adecuada.

---

### 5.7 Desarrollo iterativo y ciclos de retroalimentación

Usa un ciclo corto para planear el trabajo, probar el resultado y decidir qué sigue.

**Planear:** elige trabajo del backlog y acuerda una meta para el sprint (con tiempo fijo). **Construir:** desarrolla, prueba e integra el trabajo durante el sprint; "terminado" significa construido, probado, revisado y listo para publicarse. **Mostrar:** demostración en vivo del software funcionando ante los actores clave, no un informe de avance. **Medir:** revisa los indicadores de resultado y de adopción. **Reflexionar:** retrospectiva sobre qué salió bien, qué frenó al equipo y uno o dos compromisos concretos sobre el proceso. **Volver a priorizar:** el responsable de producto actualiza el backlog con lo aprendido.

**Mecanismos de retroalimentación:** pruebas con 3 a 5 personas usuarias reales en cada sprint; datos de analítica y operación revisados de forma continua; comentarios regulares del personal que gestiona casos (un registro compartido o una reunión semanal de 15 minutos); retroalimentación estructurada en la revisión del sprint.

**Formato de la retrospectiva:** (1) ¿Qué salió bien? (5 min) (2) ¿Qué no salió bien? (10 min) (3) ¿Qué haremos distinto? (10 min). El resultado son uno o dos compromisos concretos y accionables.

**Señales de alerta:** revisiones de sprint que se convierten en presentaciones de avance; retrospectivas que se saltan por falta de tiempo; comentarios que se recogen pero no se ve que se atiendan; indicadores que se reportan pero no llevan a ninguna acción.

---

### 5.8 Manejar el riesgo político y operativo

**Riesgos políticos y cómo manejarlos:**

| Riesgo | Cómo se manifiesta | Cómo manejarlo |
|---|---|---|
| Pérdida del patrocinio de alto nivel | Quien impulsaba el proyecto se va o deja de priorizarlo | Identificar un patrocinador alterno; informar con regularidad a los actores de alto nivel |
| Ampliación del alcance desde la dirección | Los primeros logros generan presión para crecer antes de tener bases sólidas | Definir por escrito el alcance del piloto; usar el marco de evaluación para fijar criterios explícitos de ampliación |
| Resistencia de actores clave | Las instituciones que no participaron en el diseño se vuelven opositoras | Mapear a los actores antes del piloto; involucrar pronto a quienes podrían resistirse |
| Cambio de prioridades de la administración | Una nueva dirección cambia las prioridades a las que sirve el proyecto | Sustentar el caso en resultados duraderos (reducción de costos, mejora del servicio) más que en un discurso político |

**Riesgos operativos y cómo manejarlos:**

| Riesgo | Cómo se manifiesta | Cómo manejarlo |
|---|---|---|
| Dependencia de personas clave | El proyecto depende de una o dos personas con conocimiento crítico | Documentar decisiones y arquitectura de forma continua; capacitar de forma cruzada |
| Dependencia del proveedor | El proveedor construye sistemas difíciles de traspasar o mantener sin él | Acordar en los contratos el acceso a los datos, los derechos sobre el trabajo encargado y la documentación |
| Desgaste del equipo | Un equipo con poco personal sostiene un ritmo alto por un tiempo y luego su desempeño cae | Ajustar el alcance a la capacidad del equipo; hacer de la retrospectiva un espacio seguro para hablar de la carga de trabajo |
| Acumulación de deuda técnica | La presión por entregar rápido produce atajos que hacen más difícil mantener el sistema | Definir un estándar mínimo de calidad del código antes de empezar; acordar tiempo para mantenimiento y retrabajo según los problemas que observe el equipo |

**Prácticas de gestión de riesgos:** mantener un registro de riesgos que se revise en cada planeación de sprint. Asignar explícitamente responsables de los riesgos no técnicos. Definir de antemano los criterios para escalar. Incluir puntos de revisión explícitos (al final de la fase 2 y a mitad de la fase 3).

---

### 5.9 Lista de verificación de preparación

En cada fila, anota **No listo**, **Parcialmente listo** o **Listo**, con evidencia y una persona responsable de la acción en tu copia de trabajo. Son preguntas para conversar, no una aprobación con puntaje.

| Dimensión | Indicadores de preparación | Estado |
|---|---|---|
| Problema y alcance | Falla específica del servicio documentada; población afectada definida; alcance del piloto limitado a un proceso; indicadores de línea base establecidos | — |
| Equipo | Responsable de producto con autoridad para decidir; roles centrales cubiertos; personas dedicadas al proyecto; equipo lo bastante pequeño para coordinarse | — |
| Compras y contratación | La estructura del contrato permite que el alcance evolucione; proveedor integrado al equipo; derechos sobre los datos y el trabajo encargado acordados; requisitos de transferencia de conocimiento especificados | — |
| Resultados | Indicador principal definido y medible; indicadores de salvaguarda definidos por adelantado; indicadores de adopción identificados; frecuencia de seguimiento establecida | — |
| Operación | El líder técnico confirma cómo se harán las pruebas y publicaciones de forma segura; plan de pruebas regulares con personas usuarias; registro de riesgos al día | — |
| Gobernanza | Patrocinador de alto nivel involucrado; criterios y ruta de escalamiento definidos; actores clave identificados e involucrados; plan de comunicación en marcha | — |
| Planeación después del día 90 | Criterios de evaluación definidos para continuar, ampliar, reorientar o detener; ruta de financiamiento para la siguiente fase identificada; capacidad institucional para sostener el sistema evaluada; existe un plan para retirar los sistemas anteriores | — |

---
---

<a id="module-6"></a>

## Módulo 6. Diseñar con las personas que usan el servicio

El diseño centrado en las personas consiste en aprender de quienes usan un servicio y probar los cambios con ellas. Habla con solicitantes y personal de primera línea, mapea los pasos que siguen y observa dónde se les complica. Usa lo que aprendas para mejorar el servicio antes de ampliarlo.

### 6.1 Hacer entrevistas rápidas con personas usuarias

Los equipos técnicos suelen apoyarse en supuestos sobre cómo se comportan las personas usuarias. Las entrevistas rápidas son una forma ágil de confirmar o cuestionar esos supuestos.

**Cómo hacerlo:** prepara una guía de entrevista corta para que todas las sesiones sean consistentes. Empieza con una ronda pequeña, por ejemplo de 5 a 8 personas que hayan usado o intentado usar el servicio hace poco. Incluye distintos idiomas, necesidades de acceso y experiencias; una ronda pequeña no es una encuesta representativa. Explica que la participación es voluntaria y no afectará el acceso a los servicios. Explica cómo se usarán y protegerán las notas. Concéntrate en experiencias concretas y no en opiniones: "¿Qué hiciste después?" en lugar de "¿Te gustó?". Mantén las sesiones cortas (20 a 30 minutos).

Preguntas útiles: "¿A dónde fuiste a pedir ayuda?", "¿Cuánto esperaste antes de continuar?", "¿Qué crees que te está pidiendo esta pregunta?".

**Consejos prácticos:** evita las preguntas que inducen la respuesta. Haz preguntas de seguimiento como "¿Me cuentas más sobre eso?". Anota las frases exactas que usan las personas; muchas veces revelan lenguaje confuso en tu sistema. Toma notas breves; no necesitas transcripciones completas.

**Qué buscar:** momentos de confusión o duda, soluciones improvisadas (pedir ayuda a otras personas, saltarse pasos) y diferencias entre las instrucciones y lo que la gente hace en realidad.

**Cómo armar una guía de entrevista sencilla.** Una buena guía suele tener de 5 a 7 preguntas centrales en este orden:
1. Contexto: "¿Me cuentas qué estabas intentando hacer?", "¿Ya habías hecho este trámite antes?"
2. Punto de entrada: "¿Cómo te enteraste de este trámite?", "¿Qué fue lo primero que hiciste?"
3. Recorrido paso a paso: "¿Qué hiciste después?", "¿A dónde fuiste a pedir ayuda?", "¿Cuánto esperaste antes de continuar?". Deja que la persona cuente la historia.
4. Momentos de fricción: "¿Hubo algún paso confuso o difícil?", "¿Qué creías que te pedía esta pregunta?"
5. Soluciones improvisadas y comportamiento: "¿Le pediste ayuda a alguien?", "¿Usaste otros sitios web o herramientas?"
6. Resultado: "¿Pudiste terminar el trámite?", "Si no, ¿en qué parte te detuviste?"

---

### 6.2 Mapear el recorrido del servicio

Los equipos técnicos suelen diseñar los sistemas a partir de los procesos internos: cómo se mueven los datos, cómo se dan las aprobaciones, cómo se conectan los sistemas. Las personas usuarias viven algo muy distinto: una secuencia de pasos que puede abarcar varias plataformas, oficinas y momentos de incertidumbre. Un mapa del recorrido del servicio hace visible esa experiencia.

**Cómo hacer un mapa del recorrido.** Empieza con un solo proceso claramente definido (por ejemplo, solicitar un permiso de trabajo). Mapea el recorrido paso a paso:
1. Punto de entrada: ¿cómo empieza la persona? (sitio web, derivación, oficina presencial, grupo de WhatsApp)
2. Acciones de la persona: ¿qué hace en cada paso?
3. Puntos de contacto: ¿dónde ocurre la interacción? (formulario en línea, oficina de gobierno, ONG, centro de atención telefónica)
4. Requisitos: ¿qué información o documentos se necesitan en cada paso?
5. Tiempos y retrasos: ¿cuánto tarda cada paso? ¿Hay periodos de espera o dependencias?

Fuentes: entrevistas rápidas, datos administrativos si existen y personal de primera línea. No te bases solo en la documentación interna; muchas veces refleja el proceso previsto y no el real.

**Qué buscar:** cambios de canal, pasos redundantes, pasos ocultos y cuellos de botella.

**Error común:** cuando los equipos mapean recorridos desde adentro, tienden a dibujar el "camino ideal". Busca visitas repetidas, retrasos y rutas alternas que un proceso idealizado puede dejar fuera.

---

### 6.3 Identificar puntos de fricción y abandono

Los puntos de fricción son pasos en los que las personas tienen dificultades, dudan o se equivocan. Los puntos de abandono son pasos en los que dejan el proceso por completo. No necesitas un mapa completo del recorrido para empezar a identificarlos.

**Cómo identificar puntos de fricción:**

1. Usa los datos que tengas. La analítica web puede mostrar dónde pasan más tiempo las personas, dónde abandonan los formularios, qué buscan en el sitio y qué pasos tienen tasas altas de error o rechazo.

2. Habla con el personal de primera línea. Quienes gestionan casos, atienden el centro telefónico o dan soporte pueden responder: "¿Cuál es la pregunta o la confusión que más escuchas?", "¿Dónde se atora la gente con más frecuencia?", "¿En qué momento ves que la gente se rinde?".

3. Detecta la fricción evidente en el sistema. Revisa directamente los pasos donde se pide capturar información o subir documentos: formularios largos o complejos, instrucciones poco claras o lenguaje jurídico, pasos que obligan a cambiar de dispositivo o de lugar, y requisitos para subir documentos o fotos.

> **A fondo: subir documentos y fotos**
>
> Subir documentos y fotos puede impedir que las personas completen una solicitud. Si se espera que las personas generen y suban documentos o fotos, el sistema debe ayudarlas activamente. Como mínimo: muestra ejemplos de archivos aceptables e inaceptables; valida de inmediato el tipo y tamaño del archivo y avisa de los problemas antes del envío; ofrece guías durante la captura (por ejemplo, un marco para encuadrar), y detecta los problemas lo antes posible y no al final de un proceso largo.

**Puntos de fricción frecuentes y de alto impacto:** lenguaje poco claro o legalista; requisitos de documentos que las personas no pueden cumplir fácilmente; barreras técnicas (subir archivos, problemas de formato, mal desempeño en el celular); problemas para crear una cuenta o iniciar sesión; esperas largas o inciertas sin forma de consultar el estado.

**Cómo priorizar qué arreglar:** concéntrate en los pasos que impiden completar el proceso, que afectan a muchas personas y que se pueden mejorar sin rediseñar a fondo el sistema.

---

### 6.4 Probar antes de ampliar

Una falla común es pasar directamente de identificar el problema a la implementación completa. Probar introduce un cambio sencillo pero fundamental: antes de comprometerte a construir, confirma que entiendes bien el problema y que tu solución propuesta es la correcta.

Una prueba responde una pregunta básica: ¿una persona usuaria real puede completar la tarea para la que estás diseñando? Las preguntas abstractas como "¿Se entiende esto?" producen respuestas poco confiables. Darle a la persona una tarea real la obliga a interactuar con el sistema y revela su comportamiento real.

**Cómo hacerlo:**
1. Empieza con un prototipo sencillo: un boceto en papel, una maqueta digital básica o una versión ligeramente modificada de un formulario existente.
2. Define una tarea clara ligada a un punto de fricción conocido: "Sube tu documento", "Llena esta sección de la solicitud", "Encuentra dónde empezar el trámite".
3. Empieza con una ronda pequeña de pruebas con tareas, por ejemplo con 3 a 5 participantes en sesiones de 15 a 20 minutos. Repite después de hacer cambios e incluye a personas con distintas necesidades de acceso.
4. Observa el comportamiento y no solo los comentarios: fíjate dónde dudan las personas, anota dónde se equivocan y evita guiarlas durante la tarea.

**Qué buscar:** instrucciones mal interpretadas, errores al capturar datos, momentos en que las personas se detienen o dudan y el tiempo que tardan en completar los pasos clave.

Probar no es un paso único antes del lanzamiento. Debe integrarse en todo el desarrollo: prueba los conceptos iniciales antes de construir, prueba los cambios pequeños antes de desplegarlos por completo y vuelve a probar después de hacer correcciones. Así se crea un ciclo de retroalimentación: identificar un punto de fricción → proponer una solución → probarla con personas usuarias → ajustarla según lo que observes.

---
---

Para planear la investigación, consulta la [guía de investigación con usuarios de GOV.UK](https://www.gov.uk/service-manual/user-research/plan-user-research-for-your-service).

# PARTE IV: GOBERNANZA, COMPRAS Y ESCALAMIENTO


---

<a id="module-7"></a>

## Módulo 7. Coordinar entre instituciones

Los servicios para personas migrantes suelen involucrar a varias instituciones, cada una con sus propias responsabilidades, presupuesto y sistemas. Un cambio en el registro inicial o en las derivaciones puede requerir decisiones que ningún equipo de proyecto puede tomar por su cuenta.

La gobernanza establece quién puede tomar esas decisiones, quién es responsable del trabajo y cómo se resuelven los desacuerdos. Deja por escrito estos acuerdos y revísalos cuando cambien el personal, el financiamiento o las políticas.

### 7.1 Por qué suele fallar la gobernanza en la reforma digital

**Falla 1: nadie es dueño de la visión entre instituciones.** Cada institución tiene su propia dirección, presupuesto y estructura de rendición de cuentas. Cuando una reforma abarca varias instituciones, muchas veces no existe una estructura equivalente a nivel interinstitucional. Sin esa responsabilidad compartida, las decisiones que exigen equilibrar intereses entre instituciones simplemente no se toman.

**Falla 2: autoridad para decidir poco clara.** Un grupo puede reunirse con regularidad sin poder resolver temas de financiamiento, intercambio de información o responsabilidades institucionales. Define qué puede decidir, qué requiere otra aprobación y cómo se escalarán los temas sin resolver.

**Falla 3: rendición de cuentas poco clara.** Asigna un responsable del resultado compartido y deja por escrito las responsabilidades de cada institución participante. Dale a esas personas la autoridad y los recursos que necesitan para su trabajo, con un esquema de sucesión para cuando cambie el personal.

**Falla 4: las áreas jurídica, de finanzas y de política se enteran tarde.** Involucrarlas tarde produce objeciones tardías. Preocupaciones legales que se pudieron resolver en el diseño se vuelven obstáculos después de una inversión importante. Involucra a estos equipos a tiempo para resolver los temas antes de implementar.

**Falla 5: gobernanza de datos solo en papel.** Un memorando de entendimiento firmado que el personal no ha leído, que no especifica quién es responsable de la calidad de los datos y que no tiene un mecanismo para resolver controversias es gobernanza solo en papel. La gobernanza de datos real es un conjunto de decisiones que se practican, no un conjunto de documentos firmados.

**Falla 6: iniciativas que sobreviven a sus patrocinadores.** Las iniciativas que dependen de una sola persona que las impulsa son frágiles. Las reformas duraderas se institucionalizan: quedan incorporadas en partidas presupuestales, estructuras organizacionales y prácticas operativas que se mantienen sin importar quién ocupe los puestos.

---

### 7.2 Construir coaliciones

Una coalición que funciona reúne a las personas que pueden comprometer a sus instituciones con una meta de servicio compartida. Puede operar mediante un comité directivo, una institución líder u otro esquema. Lo que importa es su autoridad y cómo da seguimiento a sus decisiones.

**Quién debe participar.** Incluye a quien es responsable de la iniciativa, a quienes dirigen las instituciones cuyo trabajo va a cambiar, a la persona líder técnica y al personal jurídico y de protección de datos necesario para decidir. Involucra al personal de primera línea y a las comunidades afectadas en el diseño del servicio. Mantén un grupo de decisión manejable y ofrece una vía clara de consulta.

**Qué hace una coalición:** respalda decisiones que las instituciones no pueden tomar por separado. Elimina obstáculos institucionales. Sus integrantes se exigen cuentas mutuamente mediante compromisos concretos y con fecha. Defiende la iniciativa cuando enfrenta presión política.

**Construye acuerdos antes de la primera reunión.** Conversa la meta del servicio con cada institución, identifica sus preocupaciones y acuerden las decisiones que requieren acción conjunta. Registra los compromisos con una persona responsable y una fecha límite. Reúnanse con la frecuencia necesaria para resolver los temas antes de que retrasen el trabajo.

**Señales de alerta:** integrantes de la coalición que mandan suplentes; agendas dominadas por informes de avance y no por decisiones; conflictos entre instituciones sin resolver que la coalición no atiende; compromisos hechos en reuniones a los que nadie da seguimiento.

---

### 7.3 Definir responsabilidades y rendición de cuentas

**Tres tipos de responsabilidad:**
- Responsabilidad sobre el resultado: alguien responde por que la reforma logre los resultados esperados y puede contestar "¿está funcionando?". Normalmente se ubica a nivel de la coalición.
- Responsabilidad sobre el producto: alguien responde por lo que hace el sistema (sus funciones, procesos y prioridades) durante toda su vida útil, no solo mientras se desarrolla.
- Responsabilidad operativa: alguien responde por el funcionamiento diario del sistema: disponibilidad, calidad de los datos, capacitación del personal, soporte a usuarios y respuesta a incidentes. La pregunta "¿a quién llaman las personas usuarias cuando algo falla?" debe tener una respuesta concreta.

**Ejemplo de responsabilidades de decisión. Adáptalo a las facultades locales**

> **AUTOR P06 — Confirmar quién tiene facultades legales y delegadas sobre el intercambio de datos, las compras, la interpretación de políticas y los presupuestos. Reemplazar los roles de ejemplo de abajo con las aprobaciones que correspondan.** [Resolver P06](open-questions.md#q06).

| Tipo de decisión | Decide | Se consulta a | Se informa a |
|---|---|---|---|
| Alcance y prioridades del piloto | Responsable de producto | Coalición | Titulares de las instituciones |
| Aprobación del intercambio de datos | Funcionarios facultados según las reglas aplicables | Responsables jurídicos y de protección de datos, instituciones participantes | Equipo técnico |
| Asignación de presupuesto | Responsable del resultado | Finanzas, coalición | Todos los actores |
| Decisiones de arquitectura del sistema | Líder técnico | Responsable de producto | Coalición |
| Selección de proveedores | Persona facultada para decidir la compra | Responsable de producto, líder técnico, personal del servicio | Instituciones participantes |
| Interpretación de políticas | Autoridad de política o jurídica facultada | Responsables del servicio y de tecnología | Instituciones participantes |
| Respuesta a incidentes | Responsable operativo | Líder técnico | Coalición, personas usuarias |

**Apoya a las personas responsables.** Quien tiene una responsabilidad necesita autoridad, tiempo y recursos para actuar, además de una forma acordada de reportar resultados y resolver problemas. Registra el puesto y a la persona que lo ocupa actualmente para que la rendición de cuentas sobreviva a un cambio de personal.

---

### 7.4 Alinear a las áreas jurídica, de finanzas y de política

**Área jurídica.** Prácticas útiles: designar un enlace jurídico y acordar tiempos de respuesta; usar horarios de consulta jurídica (un espacio fijo de 30 minutos a la semana); dejar por escrito las interpretaciones legales; priorizar la minimización de datos para reducir el riesgo legal.

**Área de finanzas.** Puede abrirse un hueco de financiamiento entre el piloto y la operación continua. Prácticas útiles: mapear las fuentes de financiamiento desde el inicio; involucrar a finanzas en el diseño del piloto; estimar pronto el costo total de propiedad.

**Área de política pública.** El software convierte las reglas de política en pasos, requisitos y decisiones. Cuando las áreas de política no participan en el diseño del sistema, la política la termina definiendo quien toma las decisiones técnicas. Prácticas útiles: involucrar a política en el mapeo de recorridos; incluir revisiones de política en los ciclos de sprint; hacer explícitas las decisiones de política que quedan incorporadas en las decisiones técnicas.

---

### 7.5 Establecer estructuras de gobernanza de datos

Acuerden cómo se recogerá, compartirá, corregirá y eliminará la información. Asigna la responsabilidad de aplicar estas reglas en el trabajo diario.

**Nueve elementos que debe cubrir la gobernanza de datos:**

| Elemento | Qué especifica |
|---|---|
| Limitación de la finalidad | Para qué se pueden y no se pueden usar los datos |
| Minimización de datos | Qué datos se recogen y comparten (el mínimo necesario) |
| Facultades legales | La base legal para recoger y compartir cada categoría de datos |
| Custodia de datos | Quién responde por la calidad y exactitud de cada dato |
| Controles de acceso | Quién puede ver qué datos y en qué condiciones |
| Conservación y eliminación | Cuánto tiempo se guardan los datos y qué pasa cuando ya no se necesitan |
| Respuesta a vulneraciones e incidentes | Quién es responsable de detectar y responder a una vulneración de datos |
| Auditoría y supervisión | Quién tiene autoridad para auditar las prácticas de datos y cómo se demuestra el cumplimiento |
| Resolución de controversias | Cómo se resuelven los desacuerdos entre instituciones sobre los datos |

**Esquemas de operación comunes:** convenios bilaterales de intercambio de datos (manejables cuando hay pocas relaciones, pero escalan mal); gobernanza centralizada en un nodo (una entidad custodia central administra los estándares para todas las instituciones); gobernanza federada (cada institución conserva su autonomía y un marco interinstitucional establece estándares mínimos).

**Riesgos específicos para personas migrantes.** La información que se recoge para dar apoyo podría luego solicitarse o usarse para otro fin, incluido el control migratorio. Evalúa ese riesgo según las reglas y los convenios aplicables. Limita lo que se recoge y quién accede, registra los accesos a información sensible y explica los usos en un lenguaje que las personas entiendan. Los controles técnicos apoyan estos acuerdos, pero no pueden garantizar que todo uso posterior sea legal o adecuado.

---

### 7.6 Modelos de operación de la gobernanza

| Modelo | Estructura | Fortalezas | Riesgos |
|---|---|---|---|
| Responsable único | Una institución tiene toda la autoridad y la rendición de cuentas. Las demás participan como implementadoras o proveedoras de datos. | Decisiones claras. Rapidez. Poco costo de coordinación. | Requiere confianza en la institución líder. Riesgo de que una institución se imponga a las demás. |
| Comité directivo con institución líder | Un comité interinstitucional supervisa; una institución líder designada tiene la autoridad operativa. | Reparte la responsabilidad sin perder claridad operativa. | El comité puede volverse un cuello de botella. Requiere una institución líder fuerte. |
| Oficina conjunta / unidad de entrega | Una nueva unidad con personal de varias instituciones y un mandato interinstitucional explícito. | Responsabilidad compartida sobre la entrega. Da a las instituciones un equipo en común. | Requiere voluntad política para crearla. Difícil de sostener sin alguien que la impulse de forma continua. |
| Modelo federado | Cada institución conserva su autoridad; un marco interinstitucional define estándares compartidos y requisitos de interoperabilidad. | Preserva la autonomía de cada institución. Los estándares compartidos pueden dar continuidad. | Puede tardar en establecerse. Altos costos de coordinación. |

---

### 7.7 Caso de estudio de Bogotá (pendiente)

> **AUTOR P05 — Entregar el caso de estudio posterior en Word y el Anexo 5 que falta. Confirmar las fuentes de las entrevistas, la autoridad institucional, la vinculación de identidades y la infraestructura antes de integrarlo.** [Resolver P05](open-questions.md#q05).

El caso de estudio anterior sigue en el paquete de origen. Su descripción técnica y su interpretación de la autoridad del comité no se han conciliado con la entrevista posterior. Esta sección reserva su lugar sin presentar esos puntos abiertos como hechos. [Fuentes y enlaces que todavía faltan](resources.md#links-to-add).

### 7.8 Lista de verificación de preparación

En cada fila, anota **No listo**, **Parcialmente listo** o **Listo**, con evidencia y una persona responsable de la acción en tu copia de trabajo. Son preguntas para conversar, no una aprobación con puntaje.

| Dimensión | Indicadores de preparación | Estado |
|---|---|---|
| Coalición | Puesto responsable y persona que lo ocupa nombrados para los resultados interinstitucionales; cada institución comprometió a alguien con poder de decisión; la coalición se ha reunido y ha producido compromisos concretos; existe un mecanismo para decidir con regularidad | — |
| Responsabilidades y rendición de cuentas | Responsabilidad sobre el resultado, el producto y la operación asignada a personas con nombre; matriz de decisiones que especifica quién decide, a quién se consulta y a quién se informa; cada responsable tiene autoridad y recursos | — |
| Jurídico / Finanzas / Política | Enlace jurídico identificado y trabajando con tiempos de respuesta acordados; facultades legales para recoger y compartir datos confirmadas por escrito; financiamiento del piloto y de la transición a la operación mapeado; áreas de política involucradas en el mapeo de recorridos y las revisiones de sprint | — |
| Gobernanza de datos | Los nueve elementos de gobernanza de datos atendidos; custodio designado para cada categoría de datos que se intercambia; estándares de limitación de la finalidad y minimización definidos; controles contra usos secundarios no autorizados evaluados | — |
| Modelo de operación | Modelo de gobernanza elegido y documentado; el modelo corresponde a cómo está distribuida la autoridad; existe un proceso para resolver conflictos interinstitucionales que no se pueden resolver a nivel técnico | — |

---
---

<a id="module-8"></a>

## Módulo 8. Decidir si ampliar y cómo hacerlo

Antes de ampliar un piloto, decide si mejoró el servicio y si la organización puede sostenerlo. Planea el traspaso, el presupuesto operativo, el soporte y las responsabilidades antes de que más sedes o personas usuarias dependan de él.

### 8.1 Por qué los pilotos se estancan

**Patrón 1: condiciones del piloto que no se pueden sostener.** Una prueba puede contar con tiempo del personal, atención del proveedor o apoyo de la dirección fuera de lo común. Evalúa cómo funcionaría con las condiciones que el servicio permanente puede costear.

**Patrón 2: el piloto se vuelve operación por inercia.** El piloto se hace, funciona y nadie toma una decisión formal. Seis meses después, el sistema atiende al doble de personas de lo previsto, corre sobre la infraestructura del piloto y lo opera un equipo que nunca tuvo recursos para operar. La transición del piloto a la operación requiere una decisión explícita, recursos explícitos y una responsabilidad explícita.

**Patrón 3: no hay ruta de financiamiento sostenible.** El financiamiento del piloto es por proyecto. El financiamiento operativo es recurrente. Sin fondos de operación, un piloto exitoso puede tener que cerrar de todos modos. Construye desde temprano el caso para el financiamiento operativo, con los costos continuos, el personal necesario y los beneficios esperados para el servicio.

**Patrón 4: equipos que no se pueden trasladar.** El equipo permanente puede necesitar capacitación o habilidades adicionales para asumir el trabajo que hacía el equipo del piloto. La transferencia de conocimiento requiere tiempo, un periodo de trabajo en paralelo y aprendizaje estructurado, no una reunión de entrega y un paquete de archivos.

**Patrón 5: ventanas políticas que se cierran.** Cuando se va quien impulsó la reforma, esta pierde su respaldo político. La institucionalización (incorporar la reforma en partidas presupuestales, estructuras organizacionales y prácticas operativas) puede ayudar a proteger la continuidad cuando cambia la dirección.

**Patrón 6: escalar demasiado rápido.** La presión por mostrar impacto puede llevar a los equipos a escalar más rápido de lo que pueden soportar los sistemas, el personal y la gobernanza. La respuesta es el escalamiento por fases, descrito en la sección 8.6.

---

### 8.2 Evaluar el desempeño del piloto

**Cuatro preguntas de evaluación:**
1. ¿El sistema mejoró el resultado para el que se diseñó?
2. ¿Las personas usuarias pueden completar la tarea para la que se construyó el sistema?
3. ¿Qué aprendió el equipo sobre el problema que no sabía al inicio?
4. ¿Qué condiciones se necesitan para continuar, ampliar o detener?

**Métodos de evaluación.** Compara los resultados con la línea base, es decir, la medición tomada antes del cambio. Revisa diferencias en el tipo de casos, la demanda, el personal y las políticas que también podrían influir en los resultados. Usa entrevistas, observación de tareas, datos de operación y una evaluación de si los resultados varían según idioma, ubicación, discapacidad u otras necesidades relevantes. Recoge solo la información necesaria para esa evaluación. Una comparación de antes y después no basta, por sí sola, para establecer causalidad.

**Prácticas para una evaluación honesta:** definir los criterios de evaluación antes de que termine el piloto. Involucrar a personas que tenían dudas sobre el piloto. Separar la evaluación de la promoción. Reportar lo que no funcionó con la misma visibilidad que lo que sí funcionó.

---

### 8.3 Decidir si continuar, ampliar, reorientar o detener

| Camino | Qué significa | Condiciones necesarias |
|---|---|---|
| Continuar | Se mantiene el alcance del piloto; el enfoque pasa a la preparación operativa | Mejoras significativas en los resultados; financiamiento operativo asegurado; responsabilidades claramente asignadas; infraestructura técnica estable |
| Ampliar | Se extiende a más sedes, personas usuarias o rutas de servicio | Las mejoras son sólidas y reproducibles; la capacidad operativa puede absorber la ampliación; gobernanza establecida para el nuevo alcance; el financiamiento cubre toda la ampliación |
| Reorientar | El enfoque cambia según lo aprendido; el problema sigue siendo el correcto | La definición del problema sigue siendo válida; la evaluación identificó qué no funcionó y por qué; hay un enfoque alternativo identificado |
| Detener | La iniciativa termina | El problema se resolvió por otros medios, o el enfoque no funciona y no hay una alternativa viable, o las condiciones institucionales ya no sostienen la iniciativa |

**Toma la decisión y déjala por escrito:** define de antemano los criterios de decisión. Asigna la autoridad para decidir a una persona con nombre. Fija una fecha límite para decidir que deje tiempo para financiar la siguiente fase o cerrar el piloto de forma segura. Documenta las razones.

---

### 8.4 Asegurar financiamiento sostenible

**Tres fases de financiamiento:**
- Financiamiento del piloto: cubre la prueba limitada y su evaluación. Estima tanto su costo como los costos probables de operación antes de comprometerte con la prueba.
- Financiamiento de transición: cubre el periodo entre el fin del piloto y la operación plena. Sistemáticamente se queda corto porque no es ni el piloto llamativo ni la operación estable.
- Financiamiento de régimen estable: cubre el costo continuo de operar el sistema a escala. Necesita un esquema presupuestal confiable que cubra operación y mantenimiento.

**Enfoques prácticos de sostenibilidad:** construir el caso del financiamiento operativo durante el piloto. Identificar pronto quién será responsable del presupuesto recurrente. Incorporar los costos en los presupuestos de los programas (apoyo de vivienda, servicios de empleo, salud) en lugar de un presupuesto digital aparte. Compartir costos entre instituciones.

**Vulnerabilidades de financiamiento propias de los servicios para personas migrantes.** Los servicios para personas migrantes están expuestos políticamente. Dos formas de mitigarlo: presentar las inversiones en términos neutrales respecto del servicio cuando sea exacto hacerlo (un sistema de registro unificado puede atender a varias poblaciones); construir alianzas con sectores más allá de quienes defienden a las personas migrantes (organizaciones laborales, empleadores, sistemas de salud).

---

### 8.5 Formar equipos y capacidades duraderas

**Planea el trabajo continuo.** Identifica quién administrará las prioridades, entenderá a las personas usuarias, administrará el sistema, dará soporte al personal y mantendrá la tecnología después del piloto. Establece el tiempo, la autoridad y el financiamiento para estas responsabilidades.

**Posibles formas de organizar el equipo.** Un equipo digital central puede apoyar varios servicios. El personal integrado en un equipo de servicio puede trabajar de cerca con la operación de primera línea. Los servicios compartidos pueden dar apoyo común a varias instituciones. Los socios externos pueden aportar ayuda especializada, con un esquema claro de traspaso y supervisión. Elige según el trabajo y la capacidad disponible.

**Inversiones en capacidades que conviene hacer pronto:** contratar al menos a una persona sénior en gestión de producto o liderazgo de servicios digitales antes de que termine el piloto. Crear una práctica de documentación. Construir relaciones con el área de compras. Establecer un canal continuo para recibir la opinión de las personas usuarias.

**Trayectorias profesionales y retención:** prácticas que ayudan a retener al personal: claridad de la misión (hacer visible la relación entre el trabajo técnico y los resultados del servicio); aprendizaje y desarrollo; rutas de liderazgo (asegurar que la experiencia digital sea un camino reconocido hacia puestos de alta dirección).

---

### 8.6 Escalamiento por fases

| Fase | Alcance | Pregunta principal |
|---|---|---|
| Piloto | Un proceso, una sede, un grupo limitado de personas usuarias. 90 a 180 días. | ¿Este enfoque mejora los resultados en condiciones controladas? |
| Estabilización | El mismo alcance del piloto. Enfoque en la preparación operativa. | ¿El sistema puede operar sin el apoyo que tuvo el piloto? |
| Ampliación controlada | Una sede o grupo de personas usuarias adicional. Lidera el equipo operativo. | ¿Las mejoras se repiten en condiciones de operación? |
| Despliegue amplio | Varias sedes o grupos de personas usuarias. El equipo operativo responde por completo. | ¿El equipo operativo puede mantener la calidad a escala? |
| Régimen estable | Todo el alcance previsto. Operación continua con mejora permanente. | ¿Qué necesita el sistema para seguir mejorando? |

**Cinco dimensiones del escalamiento:** volumen de personas usuarias. Cobertura geográfica. Cobertura de rutas de servicio. Participación de instituciones. Responsabilidad operativa (el traspaso de la rendición de cuentas del equipo del piloto al equipo operativo permanente).

**Antes de ampliar.** Revisa la confiabilidad durante un periodo adecuado para el servicio, prueba las tareas importantes con la demanda esperada y confirma que el equipo operativo puede manejar el servicio. Completa el traspaso y los arreglos de soporte, y actualiza los convenios con cualquier nueva institución participante. Un mes tranquilo no demuestra, por sí solo, que todo está listo.

---

### 8.7 Revisa el servicio después del piloto

**Señales que justifican pausar o reorientar:**
- Brecha persistente en los resultados: el resultado buscado no ha mejorado en el periodo de revisión acordado para el servicio.
- Falta de adopción: el personal o las personas usuarias evitan el sistema de manera sistemática.
- Ruptura de la gobernanza: la estructura de gobernanza interinstitucional dejó de funcionar.
- Precipicio de financiamiento: no se ha asegurado el financiamiento operativo y es poco probable que llegue.
- Desajuste con la política: un cambio de política dejó poco claro el propósito del sistema o incierta su base legal.

**Defensas estructurales contra la deriva:** revisiones anuales de desempeño con criterios de continuidad definidos y ligados a la aprobación del presupuesto. Cláusulas de vencimiento en los contratos y convenios de intercambio de datos más importantes. Auditorías de equidad hechas por partes independientes del equipo operativo. Un compromiso público de publicar los resultados de la evaluación.

---

### 8.8 Lista de verificación de preparación

En cada fila, anota **No listo**, **Parcialmente listo** o **Listo**, con evidencia y una persona responsable de la acción en tu copia de trabajo. Son preguntas para conversar, no una aprobación con puntaje.

| Dimensión | Indicadores de preparación | Estado |
|---|---|---|
| Evaluación | Indicador principal medido contra la línea base; pruebas con personas usuarias reales realizadas; indicadores operativos evaluados; análisis de equidad realizado; criterios de evaluación definidos antes de conocer los resultados | — |
| Decisión | Criterios de decisión definidos antes de que terminara el piloto; persona con poder de decisión identificada; fecha límite para decidir acordada antes de que se acabe el financiamiento; la decisión quedará documentada | — |
| Financiamiento | Financiamiento operativo (recurrente) identificado y asegurado; financiamiento de transición disponible; costo total de operación estimado de forma realista; esquemas para compartir costos entre instituciones establecidos | — |
| Institucionalización | Al menos un puesto digital de alto nivel contratado o asignado; documentación completa y accesible; canal continuo de opinión de las personas usuarias en funcionamiento; trayectorias profesionales para el personal digital definidas | — |
| Plan de escalamiento | Plan de escalamiento por fases documentado; preparación operativa evaluada en las cinco dimensiones; el equipo operativo practicó el trabajo junto con el equipo del piloto; infraestructura de soporte disponible | — |
| Gobernanza y comunicación | Responsabilidades asignadas para el nuevo alcance; convenios de gobernanza de datos con cualquier institución nueva; plan de comunicación pública para la ampliación; criterios para detener o reorientar definidos | — |

---
---

<a id="module-9"></a>

## Módulo 9. Mantener el servicio seguro y confiable

Las personas pueden depender de un servicio digital para cumplir un plazo, recibir apoyo o proteger su situación migratoria. Quienes dirigen necesitan saber qué pasa cuando falla, cómo se protege la información y quién puede actuar. El equipo técnico debe aportar evidencia para las preguntas de abajo, usando el [anexo técnico](technical-appendix.md).

### 9.1 Protege el acceso a la información

Acuerden qué personal necesita qué información, quién aprueba el acceso y cuándo termina. Revisa los accesos cuando cambian los puestos o alguien se va. Exige una protección adecuada para los inicios de sesión del personal y el acceso de proveedores, y pregunta al equipo técnico cómo evitará que una cuenta robada exponga muchos registros.

Para las personas solicitantes, prueba el inicio de sesión y la recuperación de cuenta con personas que comparten dispositivos, cambian de número de teléfono o tienen poca conectividad. Ofrece una vía con acompañamiento cuando alguien no pueda usar el proceso estándar. Explica qué información recoge el servicio y cómo pueden pedir que se corrija.

### 9.2 Revisa los cambios antes de publicarlos

Pide al equipo que demuestre las tareas que importan: iniciar una solicitud, guardar el avance, entregar un documento, consultar el estado y recibir apoyo. Prueba con datos de ejemplo adecuados antes de cambiar el servicio en operación. Pregunta cómo detectará el equipo un problema después de publicar un cambio y cómo restablecerá el servicio de forma segura.

Si el servicio es contratado, acuerden las responsabilidades del proveedor, el aviso de cambios, las pruebas y el soporte. La organización sigue siendo responsable de decidir si el servicio cumple sus necesidades.

### 9.3 Planea para interrupciones y pérdida de datos

Nombra a la persona responsable de responder cuando el servicio falle. Acuerden cómo se informará al personal y a las personas solicitantes, qué vía alternativa pueden usar y cómo se atenderán los casos urgentes o los plazos. Confirma que el equipo ha practicado restablecer el servicio y sus datos.

Pregunta cuánto tiempo puede estar fuera de servicio y cuánto trabajo reciente se podría perder. Estas decisiones definen los requisitos de recuperación y su costo. Mantén la responsabilidad de comunicarse con las personas usuarias junto a la responsabilidad de arreglar el sistema.

### 9.4 Revisa la evidencia y financia el mantenimiento

Revisa cuántas veces se completan con éxito las tareas importantes, los incidentes, los problemas de seguridad sin resolver, las solicitudes de soporte y el ejercicio de recuperación más reciente. Incluye el mantenimiento, el soporte y la seguridad en el presupuesto operativo. Acuerden cómo reportan los proveedores los problemas y cómo verifica la organización que se resolvieron.

> **AUTOR P08 — Definir las metas específicas del servicio y las responsabilidades de aprobación: cobertura de soporte, tiempo fuera de servicio y pérdida de datos aceptables, frecuencia de revisión y respuesta urgente en seguridad.** [Resolver P08](open-questions.md#q08).

### 9.5 Preguntas antes de lanzar o ampliar

| Pregunta | Evidencia que hay que pedir | Responsable y siguiente acción |
|---|---|---|
| ¿Las personas usuarias previstas pueden completar el servicio, incluidas las que necesitan acompañamiento? | Pruebas de tareas observadas, hallazgos de accesibilidad y arreglos de soporte | |
| ¿El acceso está limitado a las personas y los fines acordados? | Revisión de accesos y responsabilidades ante cambios de puesto y salidas | |
| ¿El equipo puede detectar fallas y restablecer el servicio? | Demostración del monitoreo, plan de respuesta y resultados del ejercicio de recuperación | |
| ¿Las personas pueden recibir ayuda durante una interrupción? | Comunicación con las personas usuarias y un proceso de servicio alternativo | |
| ¿El mantenimiento y la seguridad tienen financiamiento? | Presupuesto operativo, responsabilidades del proveedor y lista de problemas sin resolver | |
| ¿Los usos y la conservación de los datos están aprobados? | Facultades aplicables, convenios de intercambio de datos y proceso de eliminación | |

Usa la [lista de controles técnicos](technical-appendix.md#controls-checklist) con las personas que construyen y operan el servicio. Mantén juntas la decisión de la dirección y la evidencia técnica que la respalda.
