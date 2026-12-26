
He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E004

## Entrada 1

- **Herramienta:** ChatGPT.
- **Prompt:** «este es el script:» (seguido del contenido completo de `servicio_citas.py`).
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica. Se utilizó el código original de `src/citas_api/servicio_citas.py` para realizar el análisis.
- **Dónde lo usé (parte, archivo o pregunta):** Parte B.3, análisis del servicio de citas.
- **Propósito (para qué lo necesitaba):** Revisar las reglas de negocio y comprender el funcionamiento de los métodos `reservar`, `cancelar` e `historial`.
- **Qué hace (con mis palabras; línea a línea si es corto):** La herramienta me ayudó a identificar las condiciones que comprueba la aplicación, como los horarios permitidos, la validación del teléfono, la disponibilidad de profesionales y las restricciones para cancelar una cita.
- **Evidencia de ejecución:** Pruebas de reserva y validaciones realizadas contra la API local.

## Entrada 2

- **Herramienta:** ChatGPT.
- **Prompt:** «vale, voy a seguir con la parte C de la tarea».
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Comandos de Ruff y pytest utilizados para analizar el proyecto. Los resultados se encuentran en `docs/evidencias/lab2/`.
- **Dónde lo usé (parte, archivo o pregunta):** Parte C, diagnóstico inicial de calidad.
- **Propósito (para qué lo necesitaba):** Comprobar el estado inicial del código y conocer las métricas de calidad antes de introducir modificaciones.
- **Qué hace (con mis palabras; línea a línea si es corto):** Utilicé Ruff para detectar problemas y medir la complejidad de las funciones, pytest para comprobar las pruebas existentes y SonarQube Cloud para consultar la deuda técnica y los indicadores de calidad.
- **Evidencia de ejecución:** Evidencias C1, C2, E4 y E5.

## Entrada 3

- **Herramienta:** ChatGPT.
- **Prompt:** «estos son los campos, lo he revisado, pero ayudame por si dejo algo importante».
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica. Se recibieron explicaciones y textos para los campos del aviso de seguridad.
- **Dónde lo usé (parte, archivo o pregunta):** Parte C.5, documentación de la vulnerabilidad SQL.
- **Propósito (para qué lo necesitaba):** Documentar correctamente el problema de seguridad detectado en el historial de pacientes.
- **Qué hace (con mis palabras; línea a línea si es corto):** La herramienta me ayudó a organizar la información del aviso de seguridad, explicar el origen del problema, describir su impacto y dejar indicada la corrección que se realizará posteriormente.
- **Evidencia de ejecución:** Borrador privado de GitHub `GHSA-hxm8-gq89-5qhp`.

## Entrada 4

- **Herramienta:** ChatGPT.
- **Prompt:** Instrucción del enunciado utilizada para orientar la revisión: «Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica: línea, principio o regla que incumple, gravedad (alta, media, baja) y una propuesta concreta de cambio. Incluye diseño (SOLID), seguridad, pruebas y estilo».
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No se generó código ejecutable. Se recibió una revisión técnica que se conserva en `docs/evidencias/lab2/E8_revision-ia.md`.
- **Dónde lo usé (parte, archivo o pregunta):** Partes F.2 y F.3, revisión estructural y auditoría de IA.
- **Propósito (para qué lo necesitaba):** Comparar una revisión automática del servicio heredado con los problemas de diseño identificados durante el laboratorio.
- **Qué hace (con mis palabras; línea a línea si es corto):** La revisión señala problemas de responsabilidades, dependencias, duplicación, complejidad y capacidad de prueba. Después se contrastan sus observaciones con el código y las evidencias del laboratorio, distinguiendo las justificadas de las que requieren más comprobación.
- **Evidencia de ejecución:** `docs/evidencias/lab2/E8_revision-ia.md` y tabla de auditoría de `docs/revision-estructural.md`.

## Entrada 5

- **Herramienta:** ChatGPT.
- **Prompt:** Consultas para continuar con la refactorización de ReservaSalud, separar las responsabilidades del servicio original y comprobar que la nueva arquitectura mantiene el comportamiento de la aplicación.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Propuestas de código y comandos para trabajar con los paquetes `dominio`, `aplicacion`, `adaptadores` y `api`, preparar pruebas y verificar los contratos de arquitectura. Los cambios están reflejados en `src/citas_api/`, `tests/` y la configuración de import-linter.
- **Dónde lo usé (parte, archivo o pregunta):** Partes G y H, refactorización del servicio de citas, pruebas automatizadas y comprobaciones de arquitectura.
- **Propósito (para qué lo necesitaba):** Reorganizar el código para que las reglas de negocio no dependieran directamente de la base de datos ni de otros servicios externos, facilitando su mantenimiento y las pruebas.
- **Qué hace (con mis palabras; línea a línea si es corto):** Separé las responsabilidades del servicio original en distintos componentes. Las reglas principales quedaron en el dominio, los casos de uso en la aplicación, las implementaciones de acceso a datos en los adaptadores y los puntos de entrada en la API. Utilicé las pruebas para comprobar que la refactorización no alteraba el comportamiento esperado y los contratos de import-linter para verificar las dependencias entre paquetes.
- **Evidencia de ejecución:** Evidencias E9, E10 y E11, pruebas de pytest y Pull Requests de refactorización.

## Entrada 6

- **Herramienta:** ChatGPT.
- **Prompt:** Consultas sobre la configuración de los controles de calidad y seguridad del laboratorio, su integración en GitHub Actions y la comprobación de que los errores bloquean los cambios cuando corresponde.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Comandos de Terminal y propuestas de configuración para `.pre-commit-config.yaml`, `.github/workflows/calidad.yml`, `.semgrep/reservasalud.yml`, `.github/CODEOWNERS` y el ruleset de protección de `main`.
- **Dónde lo usé (parte, archivo o pregunta):** Parte I, implantación y comprobación de los gates G0, G1, G2 y G3.
- **Propósito (para qué lo necesitaba):** Automatizar las verificaciones de calidad y seguridad para detectar problemas antes de integrar cambios en la rama principal.
- **Qué hace (con mis palabras; línea a línea si es corto):** Configuré controles locales para comprobar el código antes de los commits y un pipeline de GitHub Actions para ejecutar pruebas, análisis de seguridad y SonarQube Cloud. Comprobé los bloqueos provocados por secretos ficticios, importaciones prohibidas y hallazgos de Semgrep. También verifiqué los requisitos de aprobación de Code Owners y los checks obligatorios de la rama principal. Cuando aparecieron problemas en las dependencias, revisé los resultados y comprobé la actualización correspondiente.
- **Evidencia de ejecución:** Evidencias E12, E14a, E14b y E14c, PR #20, PR #23 y PR #25, y ejecuciones de GitHub Actions.

## Entrada 7

- **Herramienta:** ChatGPT.
- **Prompt:** Consultas para interpretar los resultados finales del laboratorio, revisar las evidencias obtenidas, actualizar la documentación técnica y preparar el cierre de la versión 1.0.0.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Comandos de comprobación y generación de evidencias, además de propuestas de texto para `docs/quality/PLAN-ACS.md`, `docs/adr/0003-gates-de-calidad-y-seguridad.md` y `docs/lab2-bitacora.md`. También se recibieron instrucciones para preparar la versión del proyecto.
- **Dónde lo usé (parte, archivo o pregunta):** Partes I y J, revisión de resultados, documentación de decisiones, recopilación de evidencias y preparación de la entrega.
- **Propósito (para qué lo necesitaba):** Comprobar que los resultados estaban documentados correctamente, relacionar las evidencias con las pruebas realizadas y preparar una entrega verificable.
- **Qué hace (con mis palabras; línea a línea si es corto):** Comparé las métricas iniciales y finales del proyecto, revisé los resultados de las pruebas y documenté las decisiones sobre los controles de calidad. También utilicé comandos para registrar las evidencias y comprobar el estado del repositorio. Distinguí los controles que habían terminado correctamente del problema de seguridad que todavía aparecía en la vista general de SonarQube Cloud. La creación de la Release y la evidencia E15 se documentarán cuando se hayan realizado.
- **Evidencia de ejecución:** Plan ACS, ADR-0003, bitácora, índice de evidencias y comprobaciones de pytest, pre-commit, GitHub Actions y SonarQube Cloud.
