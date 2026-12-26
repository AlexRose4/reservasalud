
# ADR-0003: Incorporar controles automáticos de calidad y seguridad

- **Estado:** aceptada
- **Fecha:** 2026-12-25
- **Decisores:** Autor del desarrollo, revisor de código y responsable de calidad.

## Contexto

Durante el laboratorio se comprobó que las pruebas por sí solas no garantizan la seguridad ni la calidad del código.

El análisis inicial detectó problemas de seguridad y una dependencia vulnerable. Posteriormente, al implantar GitHub Actions, Semgrep señaló tres hallazgos bloqueantes relacionados con la construcción de consultas SQL mediante SQLAlchemy y Trivy bloqueó el pipeline por cuatro vulnerabilidades altas asociadas a `python-multipart==0.0.17`.

Las consultas se modificaron para utilizar sentencias SQL literales con parámetros, sin alterar el comportamiento esperado. La dependencia se actualizó a la versión `0.0.31` mediante Dependabot, en el PR #20.

Después de las correcciones, el PR #23 superó los cuatro controles de GitHub Actions: pruebas y arquitectura, Semgrep, Trivy y SonarQube Cloud.

También se comprobó que la protección de la rama `main` podía impedir una fusión hasta que un propietario del código aprobara el cambio. Esta prueba se realizó en el PR #25.

## Opciones consideradas

1. **Implantar controles automáticos y obligatorios.**

   Ejecutar comprobaciones antes de cada commit y en los Pull Requests. Los cambios que incumplan los criterios establecidos no podrán integrarse normalmente en `main`.

2. **Mantener únicamente las revisiones manuales.**

   Reduce la configuración necesaria, pero depende de que el revisor detecte todos los problemas.

3. **Utilizar herramientas de análisis sin bloquear las fusiones.**

   Permite consultar los resultados, pero no impide integrar cambios con errores conocidos.

4. **No incorporar controles adicionales.**

   Mantiene un proceso más sencillo, pero deja sin protección automática los problemas detectados durante el laboratorio.

## Decisión

Se adopta un proceso de calidad basado en cuatro gates:

- **G0:** pre-commit comprueba estilo, formato, secretos y contratos de arquitectura.
- **G1:** GitHub Actions ejecuta pruebas, Semgrep y Trivy.
- **G2:** SonarQube Cloud evalúa el Quality Gate.
- **G3:** CODEOWNERS y el ruleset de `main` exigen una aprobación de un propietario del código.

Los controles se integran en el flujo de Pull Requests. Las herramientas de seguridad no se desactivan para ocultar hallazgos: los problemas deben corregirse o justificarse mediante una excepción documentada.

## Consecuencias

**Positivas:**

- Se detectan problemas antes de integrar cambios en `main`.
- Las comprobaciones pueden repetirse y consultarse desde GitHub.
- Se reducen las posibilidades de introducir dependencias vulnerables.
- Los cambios necesitan revisión y aprobación.
- Las evidencias quedan relacionadas con los commits y Pull Requests.

**Negativas:**

- El pipeline añade comprobaciones al proceso de integración.
- Las herramientas y dependencias requieren mantenimiento.
- Las reglas pueden producir falsos positivos que deberán analizarse.
- Una configuración incorrecta puede bloquear cambios válidos.

**Cómo comprobaremos si la decisión funciona:**

- G0 debe rechazar commits con errores bloqueantes.
- G1 debe fallar ante vulnerabilidades o hallazgos de seguridad bloqueantes.
- G2 debe informar del resultado de SonarQube Cloud.
- G3 debe impedir fusionar un PR sin la aprobación necesaria.
- Los cambios válidos deben superar los controles.

Las pruebas y resultados se encuentran en los PR #20, #23 y #25, y en las evidencias de las Partes I y J.
