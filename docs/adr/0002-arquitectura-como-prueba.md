
# ADR-0002: Verificar automáticamente las dependencias de arquitectura

- **Estado:** propuesta
- **Fecha:** 2026-12-23
- **Decisores:** Autor del desarrollo, revisor de código y Tech Lead.

## Contexto

En la Parte G se refactorizó ReservaSalud utilizando una arquitectura de puertos y adaptadores. El objetivo era separar las reglas de negocio de los componentes técnicos, como FastAPI, PostgreSQL y SMTP.

Aunque esta separación está documentada en la ADR-0001, por sí sola no impide que se introduzcan dependencias incorrectas en modificaciones posteriores.

Por este motivo, se ha probado `import-linter` para comprobar automáticamente las relaciones entre los módulos de la aplicación.

En la ejecución inicial se analizaron 24 archivos y 32 dependencias, obteniendo tres contratos cumplidos y ninguno roto.

Después se introdujeron temporalmente dos importaciones prohibidas en `dominio/modelos.py`: `smtplib` y SQLAlchemy.

La prueba detectó dos contratos incumplidos. Además, mostró que la capa de aplicación también quedaba afectada indirectamente, aunque no importaba esos módulos de forma directa.

Los resultados se han guardado en las evidencias E11a y E11b.

## Opciones consideradas

1. **Utilizar import-linter y contratos automáticos.**

   Permite definir reglas sobre las dependencias y comprobarlas de forma repetible. Puede integrarse en las verificaciones locales y en el pipeline.

2. **Realizar únicamente revisiones manuales de arquitectura.**

   Evita incorporar herramientas adicionales, pero depende de que cada revisor detecte las importaciones incorrectas.

3. **Crear una comprobación propia utilizando el módulo `ast` de Python.**

   Permitiría personalizar las reglas, pero exigiría desarrollar y mantener un analizador específico para el proyecto.

4. **Mantener únicamente la documentación de arquitectura.**

   Sería la alternativa más sencilla, pero no impediría que el código se desviara progresivamente del diseño acordado.

## Decisión

Se propone utilizar `import-linter` como control automático de arquitectura.

Se establecen tres contratos:

- Las dependencias deben respetar la dirección de las capas API, adaptadores, aplicación y dominio.
- El dominio no puede depender de frameworks ni componentes de infraestructura.
- Los casos de uso no pueden depender de componentes técnicos externos, ni siquiera de manera indirecta.

Estos contratos se configuran en `pyproject.toml` y se ejecutarán tanto durante el desarrollo como en los controles de calidad del repositorio.

## Consecuencias

**Positivas:**

- Los incumplimientos arquitectónicos pueden detectarse automáticamente.
- Las comprobaciones son repetibles y no dependen exclusivamente de una revisión manual.
- Se detectan dependencias transitivas.
- Se facilita el mantenimiento de la separación establecida en la ADR-0001.

**Negativas:**

- Se incorpora una herramienta adicional al proceso de desarrollo.
- Las reglas deberán mantenerse si cambia la estructura de paquetes.
- Una configuración incorrecta podría permitir dependencias indebidas o bloquear cambios válidos.
- Debe evitarse añadir excepciones a los contratos sin una justificación documentada.

**Cómo comprobaremos si la decisión funciona:**

- El resultado habitual de `import-linter` debe ser **3 contratos cumplidos y 0 rotos**.
- Una importación prohibida introducida temporalmente debe provocar un fallo.
- Los contratos deberán ejecutarse en los controles automáticos de calidad.
- Cualquier excepción deberá justificarse y revisarse mediante Pull Request.

Las evidencias E11a y E11b demuestran que los contratos detectan dependencias prohibidas y vuelven a pasar después de retirarlas.
