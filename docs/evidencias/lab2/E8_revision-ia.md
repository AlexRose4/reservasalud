
# Revisión de código Python — ReservaSalud

**Herramienta:** ChatGPT  
**Fecha:** 2026-12-23  
**Modalidad:** Chat

Se revisa `src/citas_api/servicio_citas.py` como parte de una revisión técnica de diseño, seguridad, pruebas y estilo.

## Hallazgos

### 1. Violación del principio de responsabilidad única (SRP)

- **Líneas:** 29–201.
- **Gravedad:** Alta.
- **Principio:** SOLID — SRP.
- **Problema:** `ServicioCitas` realiza validaciones, aplica reglas de negocio, consulta PostgreSQL, envía SMS y gestiona errores HTTP.
- **Propuesta:** Separar las reglas de dominio, los casos de uso y los adaptadores de infraestructura.

### 2. Dependencias concretas creadas dentro del servicio

- **Líneas:** 30–36, 131 y 172.
- **Gravedad:** Alta.
- **Principio:** SOLID — DIP.
- **Problema:** El servicio crea directamente su conexión SQL y los clientes SMTP, dificultando las pruebas aisladas.
- **Propuesta:** Introducir puertos para repositorio y notificaciones, e inyectar sus implementaciones.

### 3. Acoplamiento de la lógica de negocio con FastAPI

- **Líneas:** 12, 70–87 y 150–156.
- **Gravedad:** Media.
- **Principio:** Separación de responsabilidades.
- **Problema:** Las reglas de negocio lanzan `HTTPException`, por lo que están vinculadas al framework web.
- **Propuesta:** Definir errores de dominio y traducirlos a códigos HTTP en la capa API.

### 4. Duplicación del envío de notificaciones

- **Líneas:** 122–133 y 163–174.
- **Gravedad:** Media.
- **Regla:** DRY.
- **Problema:** Los métodos `reservar` y `cancelar` repiten la preparación del mensaje y la conexión SMTP.
- **Propuesta:** Extraer un notificador reutilizable y comprobar su comportamiento mediante un doble de prueba.

### 5. Uso directo del reloj del sistema

- **Líneas:** 80, 153 y 155.
- **Gravedad:** Media.
- **Principio:** Capacidad de prueba y DIP.
- **Problema:** `datetime.now()` dificulta comprobar de forma determinista los límites temporales, especialmente la cancelación con 24 horas de antelación.
- **Propuesta:** Introducir un puerto de reloj con una implementación real y otra fija para las pruebas.

### 6. Detección incompleta de citas solapadas

- **Líneas:** 99–110.
- **Gravedad:** Alta.
- **Regla:** Corrección funcional.
- **Problema:** La consulta de disponibilidad comprueba horas de inicio iguales, pero no intervalos que se solapan. Esto permite reservar dos citas simultáneas con el mismo profesional.
- **Propuesta:** En una corrección funcional independiente, comprobar el solapamiento entre intervalos. Conservar mientras tanto la prueba de caracterización existente.

### 7. Complejidad elevada del método reservar

- **Líneas:** 67–141.
- **Gravedad:** Media.
- **Regla:** Complejidad ciclomática.
- **Problema:** El método concentra validaciones, selección de profesionales, persistencia y notificaciones. La medición inicial muestra V(G)=13.
- **Propuesta:** Dividir las responsabilidades en funciones y casos de uso de menor tamaño, manteniendo las pruebas existentes.

### 8. Tratamiento de excepciones mejorable

- **Líneas:** 76–79.
- **Gravedad:** Baja.
- **Regla:** Ruff B904.
- **Problema:** Se lanza una excepción dentro de un bloque `except` sin indicar explícitamente cómo se relaciona con la excepción capturada.
- **Propuesta:** Utilizar `raise ... from err` o `raise ... from None`, según se necesite conservar u ocultar el encadenamiento.

### 9. Riesgo de regresión por introducir cambios arquitectónicos extensos

- **Líneas:** 29–201.
- **Gravedad:** Media.
- **Regla:** Mantenibilidad y capacidad de prueba.
- **Problema:** Sustituir completamente el servicio en un único cambio podría introducir regresiones difíciles de localizar.
- **Propuesta:** Refactorizar de forma incremental, ejecutando las pruebas de caracterización después de cada modificación.

### 10. Posible problema de cierre de conexiones SMTP

- **Líneas:** 131–133 y 172–174.
- **Gravedad:** Media.
- **Regla:** Gestión de recursos.
- **Problema:** Si `send_message()` lanza una excepción, la llamada posterior a `quit()` podría no ejecutarse.
- **Propuesta:** Utilizar un gestor de contexto para garantizar el cierre de la conexión, después de comprobar el comportamiento de la implementación actual.

## Conclusión

El mayor problema de `ServicioCitas` es su concentración de responsabilidades y su dependencia directa de componentes externos.

La arquitectura de puertos y adaptadores propuesta en ADR-0001 permite abordar estos problemas, pero debe introducirse progresivamente y mantener las pruebas de caracterización en verde.

Los hallazgos son recomendaciones de revisión automática: cada uno debe contrastarse con el código y con pruebas antes de aceptarse.
