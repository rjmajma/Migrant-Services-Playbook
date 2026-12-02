# Revisión de exactitud

Realizada el 2 de diciembre de 2026 contra el borrador maestro entregado. La revisión abordó afirmaciones fácticas y técnicas con consecuencias, contradicciones internas, ejemplos numéricos y las fuentes conservadas en la revisión. No verificó resultados de proyectos no publicados ni la entrevista de Bogotá que falta; esos temas quedan asignados explícitamente al autor.

## Correcciones aplicadas

| Problema original | Cambio en el borrador revisado | Fundamento |
|---|---|---|
| Se decía que los contratos a precio fijo eran incompatibles con lo ágil | Se reemplazó por una elección de esquemas de precio según el alcance, el riesgo y las reglas locales | La [guía británica](https://assets.publishing.service.gov.uk/media/648c3c98103ca6001303a097/Contracting_for_Agile_Guidance_Note.pdf), sección 3, incluye explícitamente contratos ágiles a precio fijo |
| "Sprint de piloto de 90 días" y uso abreviado de Scrum | El piloto ahora contiene ciclos de trabajo más cortos; se aclaró que los sprints de Scrum duran un mes o menos | [Guía de Scrum](https://scrumguides.org/scrum-guide.html) |
| Se mezclaban los cambios rutinarios de contraseñas personales con la renovación de credenciales de software | Se separó la política de contraseñas personales de la gestión de credenciales de sistemas | [Guía de autenticación de NIST](https://pages.nist.gov/800-63-4/sp800-63b.html) y [guía de secretos de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) |
| El correo electrónico se presentaba como una solución intermedia general para la autenticación | Se eliminó esa recomendación y se señaló la restricción del marco de NIST | [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) |
| Los identificadores de usuario y de sesión se describían como información no personal | Se eliminó esa afirmación; se aclararon los riesgos de los registros y la exclusión de los tokens de sesión | [Guía de registros de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) |
| Las variables de entorno se presentaban como protección suficiente; la lista podía sugerir que se guardaran sus valores en el repositorio | Se excluyeron los valores secretos; se aclararon los riesgos de entrega en tiempo de ejecución y de exposición | [Guía de secretos de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) |
| Se decía que CI/CD bloquea automáticamente todos los cambios fallidos | Se distinguió entrega de despliegue y se condicionó el bloqueo a la configuración | [Documentación de GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions) |
| Se suponía que todo despliegue se podía revertir en 30 minutos | La recuperación ahora considera los efectos en la base de datos y externos; los tiempos dependen del servicio | [Guía de despliegue de AWS](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops04.html) y [análisis sobre reversiones](https://aws.amazon.com/blogs/database/part-4-build-resilient-applications-with-amazon-dynamodb-global-tables/) |
| Una región de nube separada se trataba como separación suficiente para los respaldos | Se agregó la protección frente a fallas y compromisos compartidos; se enfatizaron los ejercicios de recuperación | [Guía de CISA](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf), extracto oficial indexado; no fue posible descargarla completa directamente |
| Plazos universales para parches y frecuencias de revisión | Se reemplazaron por una priorización basada en riesgos y una decisión explícita del autor sobre las metas del servicio | [Guía de gestión de parches de NIST](https://csrc.nist.gov/pubs/sp/800/40/r4/final) |
| Pasos genéricos de mitigación de Log4Shell | Se eliminaron los parámetros y cambios de entorno específicos; usar el aviso vigente para la versión afectada | [Avisos de Apache](https://logging.apache.org/security.html) |
| Descripción incompleta de security.txt | Se agregaron los campos obligatorios Contact y Expires, HTTPS y un proceso de reporte mantenido | [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.html) |
| SOC 2 e ISO 27001 se trataban como certificaciones equivalentes | Se distinguieron los informes de la certificación y se pidió revisar su alcance y pertinencia | [AICPA](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services), [ISO](https://www.iso.org/standard/27001) |
| Opsgenie aparecía como herramienta para adoptar | Se quitó el catálogo de productos del texto principal y no se trasladó esta recomendación a los recursos | [Atlassian](https://www.atlassian.com/licensing/opsgenie): las ventas nuevas terminaron el 4 de junio de 2025; el soporte termina el 5 de abril de 2027 |
| Las opciones de gestión de casos se presentaban como categorías excluyentes | Se explicó que la licencia, el alojamiento y el soporte se traslapan; se acotaron los ejemplos | [Primero](https://www.primero.org/), [DHIS2 Tracker](https://dhis2.org/tracker/) |
| El intercambio de archivos se describía como de bajo riesgo | Se eliminó la afirmación general; comparar los controles de acceso, exposición, transferencia y conservación | Revisión técnica de los supuestos de diseño planteados; ningún método de intercambio garantiza seguridad por sí solo |
| La aprobación del intercambio de datos y la interpretación de políticas se asignaban a una coalición en todos los casos | Se marcaron como responsabilidades de ejemplo y se pidió al autor confirmar la autoridad real | Depende de la jurisdicción; P06 sigue abierta en lugar de dar asesoría legal |
| Tener la mayoría de las áreas listas se trataba como regla de decisión suficiente | Se eliminó la aprobación implícita; se marcó la regla de decisión para el autor | Hueco de razonamiento interno; P01 sigue abierta |
| Los indicadores de antes y después sugerían causalidad | Se agregó la consideración del personal, la demanda, las políticas y el tipo de casos | Aclaración de medición; no se entregó evidencia causal para los ejemplos |
| Resultados precisos de casos de estudio sin fuentes | Se marcaron los casos y las cifras como pendientes de verificación; no se inventaron citas ni se reetiquetaron como ficticios | P02 a P04 |
| Se descartaban los comités, pero después se ofrecían como modelo de gobernanza | Se replanteó en torno a la autoridad, las responsabilidades y el seguimiento | Se corrigió la contradicción interna |
| Se podía inferir que era de código abierto a partir de un repositorio público | Plataforma se describe como un repositorio público y la licencia queda por confirmar | Metadatos del repositorio y la [Definición de código abierto](https://opensource.org/osd) |

## Revisión de Plataforma

El [repositorio](https://github.com/gutsiak-tech/plataforma) se revisó a partir de su README, su lista de archivos y sus metadatos en GitHub. Describe un prototipo enfocado en datos municipales del mercado laboral y señala que el conjunto de datos procesado completo está aparte. No se identificó una página principal ni una licencia en los metadatos revisados. La plataforma no se instaló ni se ejecutó; no se agregó ninguna afirmación sobre su preparación para producción, su seguridad, resultados migratorios o impacto demostrado en programas.

## Límites pendientes

- Las cifras y los resultados de campo de P02 a P04 requieren la evidencia del autor.
- El caso de Bogotá necesita la versión posterior y la conciliación de fuentes antes de completar una revisión de exactitud a fondo. El caso anterior no se integró.
- Las obligaciones de compras y privacidad de cada país quedan en P06.
- Los precios de productos, los planes gratuitos y las listas largas de proveedores se eliminaron en lugar de conservarse como recomendaciones verificadas.
- Se revisaron algunos enlaces públicos, distinguiendo las fallas de acceso de los enlaces rotos. La limitación para descargar directamente la guía de CISA queda registrada en Recursos; el antiguo enlace genérico de ACNUR se reemplazó con un ejemplo accesible y claramente identificado de aviso de privacidad.

La [lista de preguntas abiertas](open-questions.md) separa estos temas pendientes de las correcciones ya aplicadas.


## Ejemplos de software agregados (revisados el 2 de diciembre de 2026)

El Módulo 4 ahora compara tres proyectos consolidados de código abierto según sus propósitos documentados, en lugar de clasificar qué tan adecuados son para servicios a personas migrantes. Las descripciones se verificaron con la [página de producto de Primero](https://www.primero.org/), su [información sobre código abierto](https://www.primero.org/technology), la [descripción de Tracker de DHIS2](https://dhis2.org/tracker/), la [información del proyecto CiviCRM](https://civicrm.org/about) y la [guía de CiviCase](https://docs.civicrm.org/user/en/latest/case-management/what-is-civicase/). Son ejemplos de capacidades, no evaluaciones de despliegue. La [información de soporte de Primero](https://www.primero.org/about-us) distingue la disponibilidad del código de las condiciones de acceso a configuraciones especializadas. No se afirman cifras de adopción ni una clasificación comparativa de popularidad.
