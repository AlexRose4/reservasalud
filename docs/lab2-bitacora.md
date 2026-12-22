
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

## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)
