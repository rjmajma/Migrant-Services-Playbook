# Anexo técnico

Este anexo es para quienes construyen, configuran, protegen y operan el servicio. Úsalo junto con el [Módulo 9](playbook.md#module-9), que plantea las decisiones que deben tomar quienes dirigen el servicio. Las prácticas de abajo son un punto de partida para la implementación y la revisión, no una certificación ni un estándar universal de cumplimiento.

Aquí se reúnen las orientaciones de ingeniería del antiguo Módulo 9 y el material técnico sobre intercambio de datos del Módulo 4. El borrador original sigue disponible en el paquete de origen para compararlo.

## Contenido

- [A1 Registros e intercambio entre sistemas](#a1)
- [A2 Control de versiones y revisión](#a2)
- [A3 Pruebas y publicación](#a3)
- [A4 Desempeño y monitoreo](#a4)
- [A5 Respuesta a incidentes y recuperación](#a5)
- [A6 Autenticación y acceso](#a6)
- [A7 Datos sensibles y secretos](#a7)
- [A8 Vulnerabilidades y dependencias](#a8)
- [Lista de controles](#controls-checklist)

<a id="a1"></a>

## A1 Registros e intercambio entre sistemas

Documenta la diferencia entre una persona, un hogar, un episodio de servicio y un caso legal o administrativo. Especifica cómo se relacionan los registros, qué sistema mantiene cada campo y cómo llegan las correcciones a los demás sistemas.

La vinculación de registros necesita un procedimiento para coincidencias dudosas y errores. Que dos nombres o fechas de nacimiento se parezcan no demuestra que los registros correspondan a la misma persona. Revisa las posibles coincidencias antes de tomar acciones con consecuencias y ofrece una vía para corregir registros mal vinculados. Los identificadores locales necesitan un alcance y un responsable claros. La biometría plantea preguntas adicionales de protección y exclusión, y no debe ser la respuesta por defecto cuando faltan documentos de identidad.

| Método de intercambio | Uso y contrapartidas | Preguntas por resolver |
|---|---|---|
| Intercambio periódico de archivos | Útil para actualizaciones programadas; la información puede quedar desactualizada entre envíos | ¿Cómo se cifran, transfieren, verifican, conservan y eliminan los archivos? ¿Quién resuelve las importaciones fallidas o duplicadas? |
| API | Una interfaz definida de solicitudes y respuestas; permite actualizaciones frecuentes, pero crea dependencias | ¿Quién autentica las solicitudes? ¿Qué acceso se permite? ¿Qué pasa si el otro sistema no está disponible o cambia su interfaz? |
| Acceso compartido a la base de datos | Puede conectar los sistemas de forma estrecha, pero ata el acceso y los cambios a las mismas estructuras de datos | ¿Cómo se separan los permisos? ¿Los cambios de un equipo pueden romper otro servicio? ¿Quién aprueba y audita el acceso? |

Ningún método es de bajo riesgo por naturaleza. Evalúa la información expuesta, los controles de acceso, el proceso de transferencia y las consecuencias de una falla. Acuerden definiciones, usos permitidos, corrección y conservación antes de implementar un intercambio. Reduce al mínimo la información que devuelve cada solicitud.

## A2 Control de versiones y revisión
<a id="a2"></a>

Guarda el código de la aplicación y la configuración de infraestructura que no sea secreta en un repositorio compartido. Lleva registro de qué cambió, por qué y quién lo revisó. Protege la rama principal y exige que una segunda persona revise los cambios rutinarios antes de integrarlos.

Incluye los nombres de las variables de entorno y plantillas de configuración seguras cuando sea útil; mantén los valores secretos fuera del repositorio y de su historial. No hagas cambios sin documentar directamente en el servicio en operación. Define un procedimiento de emergencia controlado, con aprobación, registro del cambio y revisión posterior.

Quien revisa debe preguntarse si el cambio cumple el requisito, maneja entradas inusuales, podría romper trabajo relacionado, expone datos sensibles o hace el servicio más difícil de usar. Automatiza las verificaciones rutinarias para que la revisión se concentre en el comportamiento y el riesgo.

**Ejemplo de código opcional:** el [cliente de API del frontend de Plataforma](https://github.com/gutsiak-tech/plataforma/blob/5e518969643450355377807dfaf9d367dab5acf3/services/web-frontend/src/lib/api/client.ts) ofrece un lugar concreto para examinar solicitudes y validación de respuestas. Sigue un indicador desde los campos solicitados hasta su visualización, incluido el manejo de datos faltantes. La [página de ejemplo](plataforma.md#evalua-el-codigo-fuente) explica las preguntas sobre acceso a datos y reutilización; esta referencia no es una evaluación de seguridad del proyecto.

## A3 Pruebas y publicación
<a id="a3"></a>

Usa varios tipos de pruebas:

- **Pruebas unitarias:** verifican una función pequeña, como la validación de un campo obligatorio.
- **Pruebas de integración:** verifican componentes conectados, como guardar una solicitud y emitir una confirmación.
- **Pruebas de extremo a extremo:** verifican una tarea completa, como enviar una solicitud y encontrarla en la vista del personal.
- **Pruebas de usabilidad y accesibilidad:** examinan si las personas pueden entender y completar las tareas con los dispositivos y el acompañamiento que usan.

Las verificaciones automáticas y manuales cumplen propósitos distintos. Automatiza las verificaciones repetibles del comportamiento importante; usa el criterio humano para la usabilidad, la accesibilidad y la exploración de situaciones inesperadas. Las pruebas reducen el riesgo, pero no pueden demostrar que un sistema no tiene defectos.

La integración continua (CI) compila y prueba automáticamente los cambios propuestos. La entrega continua deja listos para publicarse los cambios probados, que pueden seguir requiriendo aprobación. El despliegue continuo publica los cambios automáticamente después de las verificaciones configuradas. Las pruebas fallidas bloquean la integración o la publicación solo si esas reglas se configuraron. La [documentación de GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions) ilustra estos mecanismos.

Usa un entorno de pruebas (staging) separado para probar los cambios en condiciones parecidas a las de producción. Prefiere datos de prueba sintéticos o debidamente protegidos. Publica en incrementos pequeños y monitorea después los procesos importantes.

Antes de publicar, define cómo se recuperará el servicio. Volver a una versión anterior del código no necesariamente deshace los cambios en la base de datos ni las acciones externas. Revisa la compatibilidad y planea, según corresponda, una reversión, una corrección hacia adelante o una restauración de datos. Ensaya el procedimiento elegido. La [guía de AWS sobre riesgos de despliegue](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops04.html) ofrece ejemplos de implementación; no hace falta usar sus productos para aplicar los principios.

## A4 Desempeño y monitoreo
<a id="a4"></a>

Prueba la demanda esperada y los picos plausibles antes de lanzar o ampliar, incluidas la carga de documentos y las demoras de los sistemas aliados. Mide el tiempo de respuesta, las tasas de error y cuántas veces se completan con éxito las tareas críticas. Que el servicio esté en línea no significa que las personas puedan presentar una solicitud.

Monitorea las dependencias con sistemas aliados y decide cómo debe comportarse el servicio cuando estén lentos o no disponibles. Define umbrales que reflejen el impacto en las personas usuarias. Separa las alertas urgentes que requieren respuesta inmediata de los temas que se pueden revisar en horario normal. Asigna la cobertura y el escalamiento según las necesidades del servicio.

Los registros (logs) deben guardar lo suficiente para investigar un incidente: la acción, la hora y la zona horaria, el resultado y una referencia de correlación limitada. No registres contraseñas, tokens de acceso, tokens de sesión sin procesar, documentos de identidad ni información personal innecesaria. Un identificador de usuario puede seguir identificando a una persona; la seudonimización no vuelve anónimos los datos de forma automática. Restringe el acceso a los registros y su conservación. Consulta la [guía de registros de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).

## A5 Respuesta a incidentes y recuperación
<a id="a5"></a>

Mantén un manual de incidentes: instrucciones para declarar un incidente, asignar roles, proteger la evidencia, restablecer el servicio y comunicarse con el personal y las personas afectadas. Acuerda con el personal jurídico y de protección de datos las obligaciones de notificación y los plazos que apliquen.

Ante una interrupción, confirma qué tareas están afectadas, revisa los cambios recientes y usa el procedimiento de recuperación adecuado para la falla. Verifica que el servicio funcione para las personas usuarias antes de cerrar el incidente. Si se sospecha un acceso no autorizado, puede ser necesario contener e investigar además de restablecer el servicio. Revertir un cambio no resuelve, por sí solo, credenciales robadas ni datos expuestos.

**Ejemplo ilustrativo.** Después de un cambio en la validación de documentos, las solicitudes dejan de enviarse. El monitoreo alerta a la persona responsable de la respuesta. El equipo confirma qué tarea falla, revisa si es seguro volver a la versión anterior, restablece el servicio, verifica que las solicitudes se envíen e informa al personal de soporte. Después investiga el defecto en un entorno de prueba y registra el trabajo pendiente. Es un escenario didáctico, no un incidente reportado ni un tiempo de recuperación garantizado.

Después de incidentes importantes, revisa qué pasó y qué reduciría la probabilidad o el impacto de que se repita. Asigna responsables y fechas al trabajo pendiente. Define la frecuencia de revisiones y ejercicios según el riesgo y las responsabilidades del servicio; la [pregunta P08](open-questions.md#q08) sigue abierta.

Acuerden el **objetivo de tiempo de recuperación (RTO)**, es decir, el tiempo meta para restablecer el servicio, y el **objetivo de punto de recuperación (RPO)**, es decir, cuántos datos recientes puede perder el servicio sin consecuencias graves, expresado como tiempo. Prueba el proceso completo de recuperación contra estas metas.

Mantén respaldos protegidos y separados de los riesgos que afectan al sistema en operación. El esquema 3-2-1 (tres copias, dos tipos de almacenamiento, una fuera del sitio) es un patrón útil para planear, pero no prueba que se pueda recuperar la información. Tener otra región, por sí solo, no protege contra un atacante con credenciales capaces de borrar todas las copias. CISA recomienda respaldos cifrados y desconectados, y pruebas de recuperación periódicas. [Guía StopRansomware de CISA](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf).

## A6 Autenticación y acceso
<a id="a6"></a>

Exige autenticación multifactor para el acceso ordinario del personal y de administradores, y prefiere métodos resistentes al phishing cuando estén disponibles. Documenta y protege cualquier esquema de acceso de emergencia. Separa el diseño del inicio de sesión de las personas solicitantes del que usa el personal, tomando en cuenta los dispositivos compartidos, los teléfonos perdidos, las necesidades de recuperación y la sensibilidad del servicio.

Verificar un correo electrónico no equivale a una autenticación sólida. La norma NIST SP 800-63B-4 no permite el correo como método de autenticación fuera de banda dentro de su marco y trata los métodos por red telefónica como restringidos. Elige un método y un proceso de recuperación adecuados en lugar de presentar el correo como sustituto general de la autenticación multifactor. NIST también desaconseja obligar a cambiar las contraseñas personales de forma rutinaria, salvo que haya evidencia de que fueron comprometidas. Son requisitos de referencia; no significa que NIST aplique en todas las jurisdicciones. [Guía de autenticación digital de NIST](https://pages.nist.gov/800-63-4/sp800-63b.html).

Asigna los permisos según las responsabilidades de trabajo. El control de acceso basado en roles agrupa los permisos en roles como gestor de casos, supervisor o administrador. Mantén limitado el acceso rutinario; separa y monitorea el acceso administrativo elevado.

Revisa los accesos cuando una persona entra, cambia de responsabilidades o se va. Desactiva las cuentas de quien se va y revoca sesiones, tokens y accesos delegados según corresponda. No desactives una integración solo porque se fue la persona responsable: transfiere la responsabilidad, retira el acceso de esa persona y renueva las credenciales expuestas o compartidas mediante un proceso controlado.

Da a cada cuenta de servicio una persona responsable con nombre, permisos limitados y un propósito documentado. Prefiere credenciales administradas o de corta duración cuando sea posible. Limita en el tiempo el acceso de los proveedores y revísalo al terminar cada contrato. Revisa las cuentas de personas y de sistemas con una frecuencia adecuada para el servicio, y también después de cambios relevantes.

## A7 Datos sensibles y secretos
<a id="a7"></a>

Protege la información en tránsito y en almacenamiento. Usa HTTPS para el acceso desde el navegador y conexiones seguras y autenticadas entre componentes. El cifrado en reposo ayuda a proteger los datos almacenados, pero no impide el acceso desde una cuenta comprometida que tenga permiso para leerlos. Revisa los permisos además de la configuración de cifrado.

Mantén los secretos (como claves de API, credenciales de bases de datos y claves de cifrado) fuera del código fuente, de los artefactos de compilación y de los registros. Usa un almacén de secretos administrado o un mecanismo protegido en tiempo de ejecución. Las variables de entorno pueden filtrarse a través de diagnósticos o procesos hijos; no las presentes como almacenamiento seguro por sí mismas. Documenta la creación, el uso, el vencimiento, la revocación y la renovación de las credenciales de sistemas. Las políticas de contraseñas personales son un tema aparte. [Guía de gestión de secretos de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).

Recoge solo los campos necesarios para un propósito definido. Especifica la conservación por categoría y toma en cuenta las obligaciones de archivo aplicables, las retenciones por motivos legales y la eliminación en los sistemas conectados y en los respaldos. Acuerda el proceso legal con el personal responsable; ningún plazo de conservación sirve para todos los servicios.

**Ejemplo ilustrativo.** Una revisión detecta que los documentos subidos son accesibles al público porque quedó activa una configuración de prueba. Restringe el acceso, conserva la evidencia, determina la posible exposición, involucra a las personas responsables de incidentes y de protección de datos, evalúa las obligaciones de notificación y corrige la configuración y las verificaciones de publicación. La falta de registros de acceso puede limitar lo que se puede establecer; no demuestra que no haya habido accesos.

## A8 Vulnerabilidades y dependencias
<a id="a8"></a>

Mantén un inventario del software y de los servicios de terceros. Una lista de materiales de software (SBOM) identifica los componentes de software y sus versiones. Verifica si cubre el servicio desplegado y las dependencias indirectas; un inventario por sí solo no establece si algo es explotable ni si está protegido.

Revisa las dependencias cuando cambia el código y de forma programada entre publicaciones. Asigna a una persona responsable de evaluar los hallazgos. Prioriza según la exposición, la explotación, el impacto, las mitigaciones disponibles y las obligaciones aplicables. Usa una vía de emergencia cuando sea necesario, en lugar de esperar una ventana de mantenimiento rutinaria. Registra plazos y excepciones. La [guía de gestión de parches de NIST](https://csrc.nist.gov/pubs/sp/800/40/r4/final) describe la aplicación de parches como una gestión continua del riesgo. Los plazos originales de 24 a 72 horas y de dos semanas no se conservan como estándares universales; resolver la [pregunta P08](open-questions.md#q08).

Usa las recomendaciones vigentes para el producto y la versión afectados. El ejemplo anterior al estilo de Log4Shell sugería parámetros genéricos de Java y cambios en el entorno; se eliminaron porque las mitigaciones varían según la vulnerabilidad y la versión. Consulta el aviso de quien mantiene el software, como los [avisos de seguridad de Apache](https://logging.apache.org/security.html), y verifica la corrección desplegada. Si se sospecha que hubo un compromiso, investígalo por separado de la aplicación del parche.

Publica un contacto de reporte que alguien revise. Si usas `security.txt`, sírvelo por HTTPS en `/.well-known/security.txt`, incluye los campos obligatorios Contact y Expires, y mantenlo al día. Publicar el archivo no crea, por sí solo, un proceso de respuesta. [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.html).

Evalúa cómo manejan los proveedores los datos, los accesos, los subcontratistas, los incidentes y la salida. Un informe de auditoría o una certificación es un insumo más: examina su alcance, fecha, hallazgos y pertinencia para el servicio. No trates los informes SOC 2 y la certificación ISO 27001 como garantías intercambiables. Consulta la [descripción de SOC de AICPA](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services) y la [descripción de ISO 27001 de ISO](https://www.iso.org/standard/27001).

<a id="controls-checklist"></a>

## Lista de controles

En cada fila, anota **Implementado**, **Parcial**, **No atendido** o **No aplica (con razón)**. Incluye evidencia, una persona responsable y una fecha para la acción. Revísala con la frecuencia acordada y después de cambios importantes. Quien es responsable del servicio y la persona líder técnica deben acordar qué temas sin resolver impiden el lanzamiento; esta lista no ofrece una regla de aprobación automática.

| Área | Verificación | Estado | Evidencia, responsable y fecha |
|---|---|---|---|
| Registros | Los registros de persona, hogar y caso están definidos; se manejan la corrección y las coincidencias dudosas | | |
| Intercambio de datos | Propósito, campos, acceso, manejo de errores, conservación y responsabilidades de los aliados están acordados | | |
| Control de versiones | El código y la configuración no secreta tienen un historial compartido; los valores secretos están excluidos | | |
| Revisión | Los cambios rutinarios pasan por revisión de pares y las verificaciones requeridas; los cambios de emergencia están controlados y registrados | | |
| Pruebas | Las tareas importantes, las integraciones, la accesibilidad y los casos inusuales se prueban de forma adecuada | | |
| Datos de prueba | El entorno de pruebas usa datos seguros y tiene controles de acceso adecuados | | |
| Publicación | Las publicaciones son repetibles y se monitorean; las reglas de integración y publicación están configuradas como se previó | | |
| Recuperación tras cambios | Un plan ensayado de reversión o de corrección hacia adelante toma en cuenta los efectos en la base de datos y externos | | |
| Desempeño | Se probaron la demanda esperada y los picos, incluidas las dependencias importantes con aliados | | |
| Monitoreo | Las alertas reflejan el impacto en las personas usuarias; la cobertura de respuesta y el escalamiento están asignados | | |
| Registros (logs) | Los registros excluyen credenciales y datos sensibles innecesarios; el acceso y la conservación están controlados | | |
| Respuesta a incidentes | Los roles, la comunicación, el manejo de evidencia y las obligaciones de notificación aplicables están documentados | | |
| Seguimiento | Los incidentes importantes producen acciones correctivas con seguimiento y ejercicios adecuados | | |
| Acceso del personal | Los inicios de sesión usan autenticación multifactor adecuada; el acceso privilegiado y de emergencia está limitado y monitoreado | | |
| Acceso de solicitantes | El inicio de sesión, la recuperación y las vías con acompañamiento se probaron con las personas usuarias previstas | | |
| Ciclo de vida de cuentas | Los cambios de rol y las salidas activan la revisión y revocación de accesos | | |
| Cuentas de servicio | Las integraciones tienen responsables y permisos limitados; las credenciales tienen un ciclo de vida administrado | | |
| Proveedores | El acceso de proveedores, sus prácticas de datos, sus obligaciones ante incidentes, el soporte y la salida están acordados | | |
| Cifrado | Las conexiones y los datos almacenados relevantes están protegidos; los permisos se revisan por separado | | |
| Secretos | Los valores secretos se administran fuera de los repositorios y artefactos; la exposición y la revocación están atendidas | | |
| Conservación | La recolección y la conservación están justificadas y la eliminación se aplica según las obligaciones correspondientes | | |
| Respaldos | Las copias protegidas están separadas de los riesgos de falla y compromiso del sistema en operación | | |
| Restauración | La recuperación se ha ensayado contra las metas acordadas de tiempo fuera de servicio y pérdida de datos | | |
| Dependencias | Los componentes desplegados están inventariados y se revisan sus vulnerabilidades y su estado de mantenimiento | | |
| Parches | Los hallazgos se evalúan, priorizan, asignan y verifican después de atenderse | | |
| Divulgación | Existe un canal de reporte que alguien revisa; security.txt, si se usa, es válido y está al día | | |
| Documentación | La arquitectura, las instrucciones de operación, las responsabilidades y las dependencias con aliados se mantienen al día | | |
| Continuidad | Más de una persona puede hacer el trabajo crítico; el traspaso y el soporte tienen financiamiento | | |

Las categorías de herramientas y las referencias seleccionadas se mantienen en [Recursos](resources.md), en lugar de repetirse en cada sección.
