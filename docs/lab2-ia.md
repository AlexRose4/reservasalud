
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
