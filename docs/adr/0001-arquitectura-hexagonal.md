
# ADR-0001: Refactorizar ReservaSalud a puertos y adaptadores

- **Estado:** propuesta
- **Fecha:** 2026-12-23
- **Decisores:** Autor del desarrollo, revisor de código y Tech Lead.

## Contexto

Durante el diagnóstico inicial de ReservaSalud se comprobó que la clase `ServicioCitas` concentra varias responsabilidades: aplica las reglas de negocio, consulta la base de datos PostgreSQL, envía notificaciones mediante SMTP y utiliza excepciones HTTP.

Esto hace que cualquier cambio en las reglas de reserva pueda afectar a otras partes del sistema y dificulta probar el comportamiento de forma aislada.

Las mediciones de la Parte C muestran:

- El método `reservar` tiene una complejidad ciclomática V(G) de 13.
- El archivo `servicio_citas.py` presenta un hotspot de 230 puntos, obtenido a partir de 10 modificaciones y una suma de complejidades de 23.
- Marta Ruiz realizó 8 de las 10 modificaciones del servicio, lo que representa el 80 %.
- La cobertura inicial de `servicio_citas.py` es del 58 %, y la cobertura global del proyecto es del 59 %.
- Durante la revisión se confirmó una vulnerabilidad de inyección SQL en el método `historial`.

Estas cifras están registradas en las evidencias E4, E5, C1 y C2 y en `docs/lab2-bitacora.md`.

El objetivo es poder modificar y probar las reglas de citas sin depender directamente de la base de datos, el servidor de notificaciones o el framework HTTP.

## Opciones consideradas

1. **Arquitectura de puertos y adaptadores (hexagonal).**

   Separar el dominio y los casos de uso de la infraestructura mediante interfaces o puertos. PostgreSQL, SMTP y el reloj del sistema se utilizarían mediante adaptadores que se inyectan desde la configuración de la aplicación.

   Esta alternativa permite probar las reglas con implementaciones falsas en memoria y mantener los detalles tecnológicos fuera del dominio. A cambio, requiere crear más módulos y adaptar las dependencias actuales.

2. **Arquitectura clásica por capas, sin inversión de dependencias.**

   Dividir el código en controladores, servicios y repositorios, manteniendo referencias directas desde los servicios hacia las implementaciones concretas.

   Mejoraría la organización respecto al diseño actual, pero las pruebas de los servicios seguirían dependiendo en mayor medida de PostgreSQL, SMTP y otros componentes técnicos.

3. **Mantener el diseño actual y ampliar las pruebas de extremo a extremo.**

   Conservar `ServicioCitas` sin una refactorización arquitectónica y añadir pruebas completas sobre sus funcionalidades.

   Sería la alternativa que menos cambios exige inicialmente, pero no solucionaría la concentración de responsabilidades ni la dificultad de probar las reglas de forma aislada.

4. **Reescribir la aplicación desde cero.**

   Crear una nueva implementación aplicando desde el principio la arquitectura deseada.

   Permitiría reorganizar completamente el sistema, pero supondría más trabajo y aumentaría el riesgo de perder comportamientos que ya funcionan. No parece justificado para el tamaño actual de ReservaSalud.

## Decisión

Se propone utilizar una arquitectura de puertos y adaptadores.

El dominio contendrá las reglas de las citas sin importar directamente FastAPI, SQLAlchemy ni SMTP. Los casos de uso coordinarán las operaciones de reservar, cancelar y consultar historial a través de puertos.

Los adaptadores proporcionarán las implementaciones concretas necesarias para PostgreSQL, las notificaciones y el reloj del sistema.

La refactorización se realizará progresivamente durante la Parte G, después de establecer las pruebas de caracterización de la Parte E. De esta forma se podrá comprobar que los cambios estructurales no modifican el comportamiento esperado de la API.

## Consecuencias

**Positivas:**

- Las reglas de negocio podrán comprobarse con pruebas unitarias sin iniciar Docker.
- Será más sencillo sustituir PostgreSQL o SMTP por dobles de prueba.
- Las responsabilidades quedarán mejor separadas.
- Se podrán aplicar contratos automáticos de arquitectura para evitar dependencias indebidas.
- Los cambios serán más fáciles de revisar al estar distribuidos en módulos con funciones concretas.

**Negativas:**

- Será necesario crear más archivos, interfaces y adaptadores.
- La refactorización requiere tiempo y puede introducir errores si se hace de una sola vez.
- Habrá que mantener la configuración que conecta cada puerto con su adaptador.
- El equipo necesitará conocer la nueva organización para realizar cambios correctamente.

**Cómo comprobaremos si la decisión funciona:**

- Las pruebas de caracterización deberán seguir superándose después de retirar la implementación heredada: **100 % en verde**.
- Los casos de uso deberán disponer de pruebas unitarias que se ejecuten sin Docker.
- Los contratos de arquitectura comprobados con `import-linter` deberán mostrar **0 incumplimientos**.
- Se utilizará como referencia una cobertura mínima del **80 % en los módulos nuevos** de aplicación y dominio, según RC-4 del Plan ACS.
- Se comparará el tiempo de ejecución de las pruebas con las mediciones realizadas durante el laboratorio.

Si los cambios aumentan considerablemente el coste de mantenimiento o no permiten comprobar las reglas sin infraestructura, será necesario revisar esta decisión y valorar una alternativa más sencilla.
