
# Plan de ACS · ReservaSalud · v0.1

Este documento define los requisitos y controles de calidad para la API de citas de ReservaSalud. Las herramientas y configuraciones que permiten comprobarlos se mantienen en el propio repositorio.

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla inicial |
| 0.1 | 2026-12-23 | E004 | Diagnóstico inicial, requisitos de calidad, gates y riesgos del Lab 2 |

## 1. Propósito, alcance y contexto · Lab 2

ReservaSalud es una aplicación que permite gestionar citas médicas mediante una API HTTP. Sus principales operaciones son consultar especialidades, reservar citas, cancelarlas y recuperar el historial de un paciente. También envía notificaciones de confirmación.

El sistema puede ser utilizado por pacientes y por aplicaciones que necesiten consultar o gestionar citas. Por tratarse de información relacionada con la salud, la seguridad, la fiabilidad y la protección de los datos son especialmente importantes.

En el diagnóstico inicial se obtuvieron 622 líneas de código, una cobertura global del 59 %, una deuda técnica del 0,2 % y 9 problemas de seguridad señalados por SonarQube. Además, el método `reservar` presenta una complejidad ciclomática de 13.

### Requisitos de calidad según ISO/IEC 25010:2023

Los requisitos se plantean siguiendo GQM: objetivo de calidad, pregunta de comprobación y métrica.

| ID | Característica y subcaracterística | Requisito medible | Comprobación |
|---|---|---|---|
| RC-1 | Seguridad · Confidencialidad | No mantener vulnerabilidades altas o críticas abiertas más allá de los plazos del apartado 8. | Semgrep, Trivy, SonarQube y registro de vulnerabilidades. |
| RC-2 | Mantenibilidad · Modularidad | Cero contratos de arquitectura incumplidos en `main`. | `import-linter` en los gates G0 y G1. |
| RC-3 | Fiabilidad · Ausencia de fallos | El 100 % de las pruebas de caracterización debe superar el pipeline antes de fusionar cambios. | pytest y GitHub Actions. |
| RC-4 | Mantenibilidad · Capacidad para ser probado | Los casos de uso deben disponer de pruebas unitarias ejecutables sin Docker y alcanzar al menos un 80 % de cobertura en los módulos nuevos de aplicación y dominio. | pytest-cov y ejecución aislada de pruebas. |
| RC-5 | Mantenibilidad · Analizabilidad | Mantener una deuda técnica del código nuevo igual o inferior al 5 %. | SonarQube Cloud, análisis del código nuevo. |
| RC-6 | Eficiencia de rendimiento · Comportamiento temporal | Objetivo provisional: al menos el 99 % de las solicitudes de reserva completadas correctamente y latencia p95 inferior a 1 segundo en condiciones de carga definidas. | SLI y SLO pendientes de instrumentar y medir en el Lab 5. |

Los requisitos RC-1 y RC-2 se consideran prioritarios por los riesgos de seguridad y acoplamiento detectados. RC-4 responde a la necesidad de probar las reglas de negocio sin depender constantemente de PostgreSQL y del servicio de notificaciones.

Los valores de RC-4, RC-5 y RC-6 son objetivos propuestos para la evolución del sistema, no resultados ya alcanzados. RC-6 queda pendiente de validar con datos reales de rendimiento.

## 2. Marco normativo · Lab 2

**RGPD:** ReservaSalud gestiona datos personales y datos relacionados con la salud, que requieren especial protección. Las pruebas deben utilizar exclusivamente información ficticia. No se deben incluir datos reales de pacientes en capturas, registros, repositorios ni consultas a herramientas de IA. Se aplicarán minimización de datos, control de acceso y protección de la información.

**CRA y NIS2:** se tendrá en cuenta la seguridad de los componentes y dependencias, así como la gestión de vulnerabilidades y de incidentes. La aplicabilidad legal concreta dependerá de cómo se comercialice y opere el producto. Si ReservaSalud se ofrece como servicio SaaS, será necesario comprobar el ámbito de NIS2 y si el CRA resulta aplicable a los componentes o productos distribuidos. Esta comprobación continúa el análisis normativo de la Práctica 2.

**ENS:** se valorará su aplicación si el sistema llega a prestar servicios a administraciones públicas o entra en alguno de sus ámbitos de aplicación.

**AI Act:** la posible funcionalidad de sugerencia automática de huecos se considera inicialmente de riesgo mínimo según el caso presentado en el Tema 3. Esta clasificación es provisional y deberá revisarse en el Lab 3 conforme al uso efectivo y a su finalidad.

## 3. Organización y roles · Lab 2

La responsabilidad de la calidad se distribuye entre quien desarrolla, quien revisa y quien supervisa el laboratorio.

| Actividad | Autor E004 | Revisor asignado | Profesor / Tech Lead |
|---|---|---|---|
| Elaborar el plan ACS | R | C | A |
| Implementar y probar cambios | R | C | A |
| Revisar Pull Requests | C | R | A |
| Comprobar evidencias | R | C | A |
| Aprobar criterios académicos | I | C | A |

R: realiza; A: responsable último; C: consultado; I: informado.

Los propietarios del código se establecerán mediante `CODEOWNERS` en la Parte I. Las revisiones deberán quedar registradas en GitHub.

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error) · Lab 5

Pendiente de completar en el Lab 5.

Como punto de partida se conserva RC-6, relacionado con la tasa de éxito y el tiempo de respuesta de la operación de reserva. Los valores deberán comprobarse mediante mediciones antes de considerarse definitivos.

## 5. Estándares y Definition of Done · Lab 2

Un cambio se considerará terminado cuando cumpla las siguientes condiciones:

- Existe un Issue que describe el trabajo y está relacionado con el Pull Request.
- Los commits y el título del PR utilizan Conventional Commits.
- La modificación incluye las pruebas correspondientes y no rompe las pruebas de caracterización existentes.
- Se cumplen los quality gates que estén implantados en esa fase.
- La documentación se actualiza cuando cambian decisiones o comportamientos relevantes.
- El PR recibe la revisión exigida y se atienden los comentarios.
- Se mantiene una declaración adecuada del uso de IA y se revisa cualquier contenido generado con su ayuda.
- No se incluyen credenciales ni datos personales reales.

Los cambios se incorporarán a `main` mediante Pull Request, evitando los pushes directos.

## 6. Estrategia de pruebas · Lab 2 (inicio) y Lab 3

Se propone aplicar una pirámide de pruebas:

1. **Pruebas unitarias:** la mayor parte de las comprobaciones, centradas en reglas de negocio, con dobles de prueba y sin servicios externos.
2. **Pruebas de integración:** comprobación de la comunicación con PostgreSQL y el envío de notificaciones.
3. **Pruebas de extremo a extremo:** un número reducido de escenarios completos de reserva, cancelación e historial.

Antes de refactorizar se crearán pruebas de caracterización para conservar el comportamiento actual. Se aplicarán particiones de equivalencia y análisis de valores límite, especialmente sobre horarios, teléfonos y cancelaciones con 24 horas de antelación.

En el diagnóstico inicial, pytest superó la prueba existente y mostró una cobertura global del 59 %. Este valor es la línea base, no el objetivo final.

La ampliación de esta estrategia se realizará durante el Lab 3.

## 7. Quality Gates · Lab 2

Cada gate define su criterio, umbral, acción, responsable y evidencia.

| Gate y estado | Criterio | Umbral | Acción | Responsable | Evidencia |
|---|---|---|---|---|---|
| G0 · Implantado (Lab 2) | Estilo, secretos y arquitectura antes del commit | 0 errores bloqueantes de Ruff, Gitleaks e import-linter | Hard: rechazar commit | Autor | Registro de pre-commit y E12 |
| G1 · Implantado (Lab 2) | Pruebas, SAST y dependencias en cada PR | Pruebas en verde y 0 hallazgos bloqueantes de Semgrep/Trivy | Hard: bloquear PR | Autor | GitHub Actions, E13 y E14 |
| G2 · Implantado (Lab 2) | Calidad del código nuevo | Quality Gate de SonarQube en verde | Hard: bloquear fusión | Autor y revisor | SonarQube Cloud y checks del PR |
| G3 · Implantado (Lab 2) | Revisión del código por propietario | Al menos 1 aprobación válida | Hard: bloquear fusión | Revisor | CODEOWNERS, ruleset y E14 |
| G4 · Planificado (Lab 4) | Validaciones de despliegue | 100 % de comprobaciones obligatorias superadas | Hard: bloquear despliegue | Responsable de despliegue | Ejecución del pipeline |
| G5 · Planificado (Lab 3) | Validación de pruebas y calidad ampliada | Cumplimiento de los umbrales de pruebas definidos en Lab 3 | Hard: bloquear avance si falla un requisito obligatorio | Autor | Informes de pruebas |
| G6 · Planificado (Lab 5) | SLO y fiabilidad en operación | Objetivos SLI/SLO aprobados para el servicio | Soft inicialmente; endurecer tras validar mediciones | Responsable del servicio | Paneles de métricas e informes |

Los gates G0 a G3 se han implantado durante el Lab 2. Se ha comprobado su funcionamiento mediante pre-commit, GitHub Actions, SonarQube Cloud y la revisión obligatoria de Code Owners. Los umbrales de los gates posteriores son propuestas iniciales que deberán concretarse en sus respectivos laboratorios.

## 8. Seguridad y cadena de suministro · Lab 2 y Lab 4

La seguridad se abordará desde el código, las dependencias y el proceso de integración.

Se utilizarán controles SAST con Semgrep, revisión de dependencias con Trivy y Dependabot, detección de secretos mediante Gitleaks y análisis de calidad con SonarQube Cloud.

Los plazos de corrección establecidos como referencia en el plan del Tema 3 son:

| Severidad | Plazo máximo |
|---|---|
| Crítica | 48 horas |
| Alta | 7 días |

Para las severidades inferiores se concretarán los plazos en una revisión posterior del plan.

En la Parte C se confirmó una vulnerabilidad de inyección SQL en el historial de pacientes y se abrió un aviso privado de seguridad, `GHSA-hxm8-gq89-5qhp`, con severidad alta.

La corrección se realizará en la Parte E mediante una prueba que demuestre el problema, seguida del uso de SQL parametrizado y una nueva ejecución de las pruebas.

Los controles automáticos deben impedir que las vulnerabilidades conocidas se mantengan sin seguimiento. Nunca se publicarán credenciales ni datos reales.

## 9. Despliegue y gestión de cambios · Lab 4

Pendiente de completar en el Lab 4.

Como criterio inicial, todo cambio deberá estar asociado a un Pull Request y a pruebas verificables antes de integrarse.

## 10. Observabilidad e incidentes · Lab 5

Pendiente de completar en el Lab 5.

## 11. Fiabilidad y resiliencia · Lab 5

Pendiente de completar en el Lab 5.

## 12. Métricas e informes · Lab 2 y Lab 5

Las siguientes cifras corresponden al diagnóstico inicial de la Parte C.

| Indicador | Línea base | v1.0.0 |
|---|---:|---|
| Líneas de código analizadas | 622 | 392 |
| Cobertura global de pruebas | 59 % | 98 % (pytest local) |
| Cobertura de `servicio_citas.py` | 58 % | No aplica: eliminado |
| Cobertura de `dominio/agenda.py` | 0 % | 100 % |
| Deuda técnica | 36 minutos | 0 minutos |
| Ratio de deuda técnica | 0,2 % | 0,0 % |
| Calificación de mantenibilidad | A | A |
| Duplicación | 0 % | 0 % |
| Vulnerabilidades señaladas por SonarQube | 9 | 1 problema de seguridad (Blocker) |
| Problemas de fiabilidad señalados | 18 | 0 |
| Complejidad V(G) de `reservar` | 13 | No aplica: método eliminado |
| Hotspot de `servicio_citas.py` | 230 | No aplica: archivo eliminado |
| Participación del autor principal en el servicio | 80 % | No recalculado |

Los valores finales proceden de pytest local y SonarQube Cloud. La cobertura de SonarQube es del 99,3 % y la complejidad ciclomática máxima actual medida con Ruff es 8. SonarQube mantiene un hallazgo de seguridad Blocker en `api/app.py`, por lo que el Quality Gate general de `main` figura como Failed. Los controles del PR #25 finalizaron en verde.

Las evidencias principales de la línea base son E4 y E5, acompañadas por C1 y C2.

## 13. Riesgos · Lab 2

| Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|
| Inyección SQL en el historial | Alta | Alto | Prueba de regresión, parametrización de consultas y análisis SAST. |
| Concentración de conocimiento en un único desarrollador | Alta | Medio | Revisiones cruzadas, documentación de decisiones y pruebas automatizadas. |
| Cambios que alteren reglas existentes de reserva y cancelación | Media | Alto | Pruebas de caracterización antes de refactorizar. |
| Dependencia excesiva de PostgreSQL y SMTP para probar el negocio | Alta | Medio | Separación mediante puertos y adaptadores y uso de dobles de prueba. |
| Vulnerabilidades en dependencias externas | Media | Alto | Dependabot, Trivy y seguimiento de avisos de seguridad. |

La concentración de conocimiento se fundamenta en el historial del servicio: 8 de sus 10 cambios fueron realizados por Marta Ruiz.

El riesgo de regresiones se relaciona con la complejidad de `reservar` y con el hotspot de 230 puntos detectado en el diagnóstico.

## 14. Mejora continua y revisión · Lab 2

El plan se mantendrá versionado junto al código y se actualizará mediante Pull Requests.

Se revisará al finalizar cada laboratorio o cuando aparezcan vulnerabilidades, cambios importantes de arquitectura o nuevos requisitos de calidad.

El autor preparará las modificaciones, el revisor comprobará el contenido y el profesor actuará como responsable académico de los criterios de aceptación.

El historial de cambios permanecerá en Git y en la tabla de versiones de este documento. Las decisiones arquitectónicas relevantes se documentarán mediante ADR independientes.
