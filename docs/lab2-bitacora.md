
# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví. Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

### Preparación del entorno

Para comenzar la práctica, comprobé las herramientas que tenía instaladas en mi equipo. Como estaba utilizando Python 3.11.5 desde Anaconda y el laboratorio requiere Python 3.12, instalé la versión 3.12.16 y preparé un entorno virtual independiente para el proyecto.

También comprobé que Git, GitHub CLI, Docker y Docker Compose funcionaban correctamente. Al principio, Docker no estaba funcionando, pero se solucionó al iniciar Docker Desktop.

Una vez preparado el entorno, instalé las dependencias del proyecto sin que se produjeran errores.

### Preparación del repositorio

Descomprimí el archivo facilitado por el profesor y comprobé que conservaba los 15 commits originales y la etiqueta `lab2-inicio`.

Después creé el repositorio público `AlexRose4/reservasalud` en GitHub. Configuré la plantilla de Pull Request mediante el PR #2 y Dependabot mediante el PR #4. Ambos cambios se incorporaron a la rama principal utilizando *Squash and merge*.

También configuré la regla `main protegida` para impedir cambios directos sobre la rama principal. Para comprobar que funcionaba, intenté realizar un push directo y GitHub lo rechazó con el error `GH013`, tal como estaba previsto.

Finalmente, activé las cuatro opciones de seguridad de Dependabot indicadas en el enunciado.

### Puesta en marcha de ReservaSalud

Una vez preparado el repositorio, arranqué los servicios con Docker. PostgreSQL, Mailpit y la API se iniciaron correctamente.

Accedí a la documentación de la API mediante Swagger y realicé una primera reserva de prueba para cardiología, el 28 de diciembre de 2026 a las 10:00. La aplicación respondió con el código HTTP 201, asignó la cita a la Dra. Lucía Ferrer y estableció una duración de 45 minutos.

Después comprobé en Mailpit que se había recibido el mensaje de confirmación con los datos de la reserva.

Para generar la evidencia E3, realicé otra reserva el 29 de diciembre a las 11:00. Comprobé que se guardaba correctamente, aparecía en el historial del paciente y generaba su correspondiente notificación.

### Comprobación de las validaciones

Revisé el archivo `servicio_citas.py` para identificar las principales condiciones que comprueba la aplicación antes de aceptar una reserva.

Después ejecuté tres solicitudes con datos incorrectos: una especialidad que no existe, un teléfono demasiado corto y una reserva fuera del horario permitido.

En los tres casos, la API devolvió el código HTTP 422 junto con el mensaje correspondiente al error.

### Parte C — Diagnóstico inicial de calidad

**Análisis con SonarQube Cloud**

Para analizar el estado inicial de ReservaSalud, configuré el proyecto en SonarQube Cloud y realicé un análisis automático sobre la rama `main`.

El análisis registró 622 líneas de código, una calificación A en mantenibilidad, una deuda técnica estimada de 36 minutos y un porcentaje de duplicación del 0 %. También señaló 9 problemas de seguridad y 18 de fiabilidad, además de 0 problemas de mantenibilidad en el resumen.

Aunque la calificación de mantenibilidad es buena, durante la revisión del código se identificaron aspectos del diseño que no quedan completamente reflejados en esa nota. Por ejemplo, la clase `ServicioCitas` concentra las reglas de negocio, el acceso a la base de datos y el envío de notificaciones.

**Análisis con Ruff y complejidad ciclomática**

Al ejecutar Ruff se detectó un único error de la regla B904, relacionado con la forma de lanzar excepciones dentro de un bloque `except`.

Después medí la complejidad ciclomática de las funciones principales:

| Función | Complejidad V(G) |
|---|---:|
| crear_tablas | 3 |
| reservar | 13 |
| cancelar | 5 |
| historial | 2 |

El método `reservar` es el que presenta una mayor complejidad, con un valor de 13. Por su parte, `cancelar` tiene un valor de 5, que coincide con sus cuatro decisiones condicionales más el camino inicial.

**Historial de Git y hotspots**

El análisis del historial original mostró que `servicio_citas.py` se había modificado en 10 commits, mientras que `main.py` aparecía en 3.

Al combinar el número de cambios con la complejidad ciclomática, se obtuvieron las siguientes puntuaciones:

| Archivo | Cambios | Suma V(G) | Puntuación |
|---|---:|---:|---:|
| servicio_citas.py | 10 | 23 | 230 |
| main.py | 3 | 5 | 15 |

La puntuación de `servicio_citas.py` es aproximadamente 15,3 veces superior a la de `main.py`. Esto permite identificarlo como el principal hotspot del proyecto.

También comprobé que Marta Ruiz realizó 8 de los 10 cambios del servicio, lo que representa el 80 %. Esta concentración supone un riesgo para el mantenimiento, ya que gran parte del conocimiento sobre ese archivo puede depender de una sola persona.

Respecto a los mensajes del historial, de los 15 commits originales, 4 siguen el formato Conventional Commits de manera estricta.

**Cálculo de la deuda técnica**

SonarQube estimó una deuda técnica de 36 minutos para 622 líneas de código. Aplicando el coste de desarrollo de 30 minutos por línea, el cálculo es:

Ratio = 36 / (622 × 30) × 100 = 0,193 %

El resultado redondeado es un 0,2 %, que coincide con el valor mostrado por SonarQube y corresponde a una calificación A.

Sin embargo, esta calificación no significa que el código esté libre de problemas. La complejidad, el acoplamiento con servicios externos y los riesgos de seguridad también deben tenerse en cuenta para valorar su calidad.

**Comprobación de seguridad**

Durante la revisión del método `historial` identifiqué que el teléfono se incorporaba directamente a una consulta SQL mediante una *f-string*, en lugar de utilizar una consulta parametrizada.

Realicé una comprobación contra la API local utilizando datos ficticios. La consulta normal devolvió una lista vacía con HTTP 200, mientras que la consulta manipulada devolvió información de una cita que no correspondía al teléfono solicitado, también con HTTP 200.

Con esta prueba se confirmó la vulnerabilidad de inyección SQL. Para documentarla creé un aviso privado de seguridad en GitHub con el identificador `GHSA-hxm8-gq89-5qhp`, clasificado como CWE-89 y severidad High.

La vulnerabilidad queda pendiente de corregir en la Parte E, donde se añadirá una prueba automatizada para comprobar que la solución funciona.

**Pruebas y cobertura**

La prueba automatizada inicial terminó correctamente, con una cobertura global del 59 %.

| Archivo | Cobertura |
|---|---:|
| servicio_citas.py | 58 % |
| main.py | 81 % |
| dominio/agenda.py | 0 % |
| Total | 59 % |

Estos resultados muestran que todavía hay partes importantes del código sin cubrir mediante pruebas, especialmente el módulo de dominio.

### Evidencias obtenidas

Durante la sesión quedaron generadas las siguientes evidencias:

- **E1:** versiones de las herramientas instaladas.
- **E2:** rechazo del push directo a `main`.
- **E2b:** comprobación del ruleset activo.
- **E3:** reserva, historial y notificación en Mailpit.
- **E4:** métricas iniciales de SonarQube Cloud.
- **E5:** historial de Git, bus factor y complejidad ciclomática.

También quedaron guardadas dos mediciones complementarias: C1, con el resultado de pytest y la cobertura inicial, y C2, con el error detectado por Ruff.

Con estos resultados queda realizado el diagnóstico inicial de calidad. La corrección de la vulnerabilidad y las mejoras de arquitectura se abordarán en las siguientes partes del laboratorio.

## Sesión 2 (Partes D a F)

### Plan de aseguramiento de la calidad

A partir de los resultados del diagnóstico inicial, preparé el Plan de
Aseguramiento de la Calidad del Software (ACS). Identifiqué requisitos
de calidad medibles, sus criterios de aceptación y los controles
necesarios para comprobarlos.

Organicé las actuaciones por prioridad, especialmente las relacionadas
con seguridad, pruebas y mantenibilidad. También definí los gates de
calidad, sus umbrales, responsables y evidencias.

El plan quedó documentado en `docs/quality/PLAN-ACS.md` y se utilizó
como referencia durante las siguientes partes del laboratorio.

### Pruebas y corrección de problemas

Preparé pruebas para caracterizar el comportamiento existente antes
de modificar la arquitectura. Incorporé casos de validación y pruebas
con técnicas de partición de equivalencia y valores límite.

Una de las comprobaciones más importantes fue la vulnerabilidad
de inyección SQL encontrada en el historial de pacientes. La corrección
consistió en sustituir las consultas construidas dinámicamente por
consultas parametrizadas y verificar el comportamiento resultante.

Las pruebas permitieron comprobar tanto los escenarios correctos como
los errores esperados, evitando depender únicamente de las pruebas
manuales de la API.

### Revisión estructural y apoyo de IA

Revisé el diseño del servicio heredado, prestando atención a la
concentración de responsabilidades, las dependencias externas, la
complejidad y la dificultad para realizar pruebas aisladas.

Utilicé una revisión asistida por IA como apoyo para identificar
posibles problemas. Contrasté sus observaciones con el código y
documenté cuáles estaban justificadas y cuáles necesitaban
comprobaciones adicionales.

Las conclusiones y la auditoría quedaron recogidas en los documentos
de revisión estructural y en la evidencia E8.

### Relación de cambios y evidencias de la sesión 2

El Plan ACS v0.1 y ADR-0001 se incorporaron mediante el
[PR #8](https://github.com/AlexRose4/reservasalud/pull/8).

La suite de caracterización quedó recogida en el
[PR #10](https://github.com/AlexRose4/reservasalud/pull/10).
La primera evidencia E6 registró 29 casos superados.

Para corregir la inyección SQL, comprobé primero el fallo
con E7a y después su resolución con E7b. La corrección
se integró mediante el
[PR #12](https://github.com/AlexRose4/reservasalud/pull/12).
Una segunda evidencia E6 registró la caracterización
completa tras corregir la consulta.

La revisión estructural y la auditoría de IA quedaron
incorporadas mediante el
[PR #14](https://github.com/AlexRose4/reservasalud/pull/14),
con los resultados de E8 y la documentación de revisión.

---

### Discusión técnica de la revisión estructural

La auditoría de la Parte F contiene diez observaciones de IA
contrastadas con el código heredado y las evidencias del
laboratorio. Nueve se clasificaron como correctas, una de
ellas con matices, y una como discutible.

En el PR #14 se planteó una cuestión sobre el cierre de
las conexiones SMTP si falla `send_message()`. La
respuesta fue comprobar primero ese escenario mediante
una prueba que reproduzca la excepción, antes de
modificar el código.

- Comentario de revisión:
  https://github.com/AlexRose4/reservasalud/pull/14#discussion_r5039035784
- Respuesta técnica:
  https://github.com/AlexRose4/reservasalud/pull/14#discussion_r5039042582

Esta discusión corresponde a una revisión del propio
repositorio ReservaSalud. No se contabiliza como
revisión del repositorio de otro estudiante.

## Sesión 3 (Partes G y H)

### Refactorización y separación de responsabilidades

Reorganicé ReservaSalud en paquetes de dominio, aplicación,
adaptadores y API. El objetivo fue separar las reglas de negocio
de la infraestructura y facilitar las pruebas.

La refactorización se realizó por pasos, manteniendo las
comprobaciones de regresión. Una vez trasladadas las
responsabilidades necesarias, eliminé el antiguo
`servicio_citas.py`.

Incorporé contratos de arquitectura mediante import-linter
para comprobar las dependencias permitidas entre paquetes.

### Pruebas y dobles de prueba

Adapté las pruebas a la nueva organización e incorporé dobles
de prueba para reducir la dependencia de servicios externos
en los casos que correspondía.

Comprobé que las pruebas unitarias podían ejecutarse con
Docker detenido. También medí los tiempos de ejecución
de las suites y revisé las evidencias de las pruebas
de contratos de arquitectura.

Las evidencias E9, E10 y E11 recogen estas comprobaciones.

### Resultado de las mediciones

La ejecución final de pytest que se tomó como referencia
terminó con 43 pruebas superadas y una cobertura global
del 98 % en local.

El módulo `dominio/agenda.py` alcanzó el 100 % de cobertura.
En SonarQube Cloud la cobertura registrada fue del 99,3 %,
la deuda técnica de 0 minutos y la mantenibilidad A.

La complejidad ciclomática máxima actual medida con Ruff
fue de 8. Estos datos se incorporaron al Plan ACS para
compararlos con la situación inicial.

### Relación de cambios y evidencias de la sesión 3

La migración hacia puertos y adaptadores se incorporó
mediante el
[PR #15](https://github.com/AlexRose4/reservasalud/pull/15).
La evidencia E9 recoge la comprobación de la
caracterización después de eliminar el servicio heredado.

Las pruebas unitarias con dobles se integraron mediante el
[PR #17](https://github.com/AlexRose4/reservasalud/pull/17).
E10a contiene cinco ejecuciones de cada suite y E10b
documenta las pruebas unitarias en verde con Docker parado.

Los contratos de arquitectura se integraron mediante el
[PR #19](https://github.com/AlexRose4/reservasalud/pull/19).
E11a registra dos incumplimientos provocados para comprobar
los bloqueos y E11b registra los tres contratos cumplidos.

---

### Comparación de tiempos de las suites

Para comparar las pruebas de caracterización con las unitarias,
ejecuté cinco veces cada suite mediante `scripts/medir_suites.sh`.

| Medición | Caracterización | Unitarias |
|---|---:|---:|
| Pruebas ejecutadas | 30 | 13 |
| Número de ejecuciones | 5 | 5 |
| Tiempo medio de la suite | 1,359 s | 0,012 s |
| Tiempo medio por prueba | 45,3 ms | 0,9 ms |

Las pruebas unitarias se ejecutaron más rápidamente en esta
medición y pudieron comprobarse con Docker detenido.

La comparación es orientativa porque ambas suites contienen
un número diferente de pruebas y utilizan dependencias
distintas. Por ello, no se puede atribuir toda la diferencia
de tiempos únicamente a la arquitectura.

Los resultados completos se conservan en la evidencia E10a.

## Sesión 4 (Partes I y J)

### Implantación de los controles de calidad

Configuré los controles G0 a G3. En G0 utilicé pre-commit
con Ruff, Gitleaks e import-linter para comprobar estilo,
secretos y contratos de arquitectura antes de aceptar
un commit.

En GitHub Actions configuré los trabajos obligatorios
de pruebas y arquitectura, Semgrep, Trivy y SonarQube Cloud.

Durante las primeras ejecuciones aparecieron tres hallazgos
bloqueantes de Semgrep y problemas de seguridad relacionados
con la dependencia `python-multipart==0.0.17`.
La dependencia se actualizó a `0.0.31` mediante Dependabot.

Posteriormente, el PR #23 superó los cuatro controles
del pipeline.

### Protección de main y pruebas negativas

Comprobé el bloqueo de commits que incluían un secreto
ficticio y de cambios que incumplían los contratos de
arquitectura. Los resultados se conservaron en E12.

También verifiqué que la regla propia de Semgrep
`sql-construida-con-cadenas` detectaba consultas SQL
dinámicas, incluso cuando `text` se importa directamente
de SQLAlchemy. La prueba produjo un hallazgo bloqueante
y un código de salida 1, registrado en E14c.

Configuré el ruleset de `main` para exigir una aprobación
de Code Owner y cuatro checks obligatorios. En el PR #25
comprobé el bloqueo de la fusión sin aprobación y la
posibilidad de fusionar después de una revisión válida.

### Revisión de resultados y limitaciones

Actualicé el Plan ACS con los resultados finales y
documenté la decisión sobre los gates mediante ADR-0003.

Aunque los controles del PR finalizaron en verde,
la vista general de SonarQube para `main` todavía
mostraba un problema de seguridad de nivel Blocker,
por lo que su Quality Gate general figuraba como Failed.
Dejé constancia de esta diferencia en lugar de presentar
el resultado como si no existieran problemas pendientes.

### Referencias de las comprobaciones de G0 a G3

La actualización de la dependencia vulnerable se integró en el
[PR #20](https://github.com/AlexRose4/reservasalud/pull/20).
Trivy había detectado cuatro vulnerabilidades HIGH en
`python-multipart==0.0.17`, documentadas en E13c.

La configuración de G0 se integró en el
[PR #22](https://github.com/AlexRose4/reservasalud/pull/22).

Los cuatro controles del pipeline se incorporaron mediante el
[PR #23](https://github.com/AlexRose4/reservasalud/pull/23).
La ejecución 51580976358 terminó correctamente en los
cuatro trabajos obligatorios.

CODEOWNERS se configuró en el
[PR #24](https://github.com/AlexRose4/reservasalud/pull/24).
El [PR #25](https://github.com/AlexRose4/reservasalud/pull/25)
sirvió para verificar el requisito de aprobación antes
de fusionar cambios en `main`.

Las evidencias E12, E13 y E14 conservan los resultados
de las pruebas de bloqueo y de las correcciones.

### Cierre y entrega

Actualicé la versión declarada del proyecto a `1.0.0`.
El cierre documental se incorporó mediante el
[PR #26](https://github.com/AlexRose4/reservasalud/pull/26), aprobado por el Code Owner y fusionado
después de superar los cuatro controles obligatorios
de GitHub Actions.

Publiqué la [Release v1.0.0](https://github.com/AlexRose4/reservasalud/releases/tag/v1.0.0) sobre el commit
`de77c5d`, con las notas de versión y los archivos
`evidencias-lab2-E004.tar.gz` y
`evidencias-lab2-E004.tar.gz.sha256`.

Comprobé que la etiqueta apunta al commit de cierre
y que la suma SHA-256 del paquete es correcta.
La evidencia E15 registra la Release y los dos adjuntos.

La evidencia E15 se incorporará al repositorio mediante
un último Pull Request de documentación.
