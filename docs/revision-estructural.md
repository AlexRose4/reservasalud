
# Revisión estructural · ReservaSalud · Lab 2 · E004

## F.1 — Análisis del código heredado

Se revisa `src/citas_api/servicio_citas.py` para identificar problemas de diseño relacionados con SOLID, acoplamiento y duplicación. Se utilizan las mediciones de la Parte C y las pruebas de caracterización de la Parte E.

| Principio o problema | Ubicación | Severidad | Comentario de revisión |
|---|---|---|---|
| SRP — Responsabilidad única | Clase `ServicioCitas`, líneas 29–188 | Alta | **issue (blocking):** La clase concentra validación de datos, reglas de negocio, consultas SQL y envío de notificaciones. Tiene varios motivos para cambiar. Propongo separar dominio, casos de uso y adaptadores, siguiendo la ADR-0001. |
| DIP — Inversión de dependencias | Constructor, línea 35; SMTP, líneas 131 y 172 | Alta | **issue (blocking):** El servicio crea directamente su conexión a la base de datos y los clientes SMTP. Esto dificulta sustituir esas dependencias durante las pruebas. Propongo definir puertos e inyectar adaptadores. |
| Acoplamiento entre negocio y HTTP | Líneas 70–87 y 150–156 | Media | **suggestion:** Las reglas de negocio lanzan directamente `HTTPException`, por lo que dependen de FastAPI. Propongo utilizar excepciones propias del dominio y traducirlas a respuestas HTTP en la capa API. |
| DRY — Código duplicado | Líneas 122–133 y 163–174 | Media | **suggestion:** La preparación y el envío de notificaciones se repiten en `reservar` y `cancelar`. Propongo centralizar el envío mediante un puerto de notificación. |

### Relación con el diagnóstico

En la Parte C se comprobó que `reservar` tiene complejidad ciclomática 13 y que `servicio_citas.py` presenta un hotspot de 230 puntos.

Estos resultados refuerzan la necesidad de dividir las responsabilidades, aunque la refactorización deberá conservar el comportamiento actual.

Las 30 pruebas de caracterización superadas en la Parte E servirán para comprobar que la nueva arquitectura no introduce regresiones.


## F.2 — Revisión realizada con IA

Se solicitó a ChatGPT una revisión técnica de `servicio_citas.py`, centrada en diseño SOLID, seguridad, pruebas y estilo.

La respuesta original se conserva sin modificar en `docs/evidencias/lab2/E8_revision-ia.md`.

La revisión incluye diez observaciones, que se contrastan con el código y las pruebas del laboratorio antes de aceptar sus recomendaciones.

## F.3 — Auditoría de las observaciones de IA

| Nº | Observación de IA | Clasificación propuesta | Comprobación |
|---|---|---|---|
| 1 | Incumplimiento de SRP | Correcta | La clase `ServicioCitas` contiene validaciones, acceso SQL y notificaciones. Métodos `reservar`, `cancelar` e `historial`. |
| 2 | Dependencias concretas y DIP | Correcta | En la línea 35 se crea el motor SQL; en las líneas 131 y 172 se crean clientes SMTP. |
| 3 | Acoplamiento con FastAPI | Correcta | El servicio importa `HTTPException` en la línea 12 y la utiliza dentro de las reglas de negocio. |
| 4 | Duplicación de notificaciones | Correcta | Los métodos `reservar` y `cancelar` repiten la construcción y el envío de mensajes. |
| 5 | Uso directo de `datetime.now()` | Correcta | Aparece en las líneas 80, 153 y 155, lo que dificulta probar límites temporales mediante un reloj controlado. |
| 6 | Citas solapadas | Correcta | `test_citas_solapadas_a_1000_y_1015` demuestra que se asigna el mismo profesional. Issue #9. |
| 7 | Complejidad elevada de `reservar` | Correcta | La evidencia E5 recoge V(G)=13, obtenido con Ruff. |
| 8 | Tratamiento de excepciones B904 | Correcta | La evidencia C2 y Ruff identifican B904 en la línea 79. |
| 9 | Riesgo de regresión por refactorización extensa | Discutible | Es un riesgo razonable, pero no demuestra un defecto concreto del código. La suite de 30 pruebas sirve para controlar las regresiones. |
| 10 | Cierre de conexiones SMTP | Correcta, con matices | `quit()` se ejecuta después de `send_message()`. Si este falla, no se alcanza el cierre explícito. No se ha reproducido todavía el fallo en una prueba. |

### Valoración de la revisión

La mayoría de las observaciones están respaldadas por el código o por las evidencias del laboratorio.

La observación 9 se clasifica como discutible porque describe una posibilidad futura, no un fallo demostrado. La observación 10 identifica una ruta de ejecución que convendría probar antes de modificar el código.

La revisión automática resulta útil para localizar problemas, pero las propuestas deben comprobarse con mediciones y pruebas. Por ese motivo, la refactorización de la Parte G se realizará de forma progresiva, utilizando la suite de caracterización como control.

