# Índice de evidencias · Lab 2 · E004

| ID | Qué demuestra | Archivo | Commit | Enlace (PR, ejecución del pipeline o Release) |
|---|---|---|---|---|
| E1 | Versiones del equipo E004 | [E1_20261222T153413Z.txt](E1_20261222T153413Z.txt) | `19f1353` |  |
| E2 | Push directo a main rechazado por el ruleset | [E2_20261222T153655Z.txt](E2_20261222T153655Z.txt) | `7e37f1b` |  |
| E2b | Ruleset activo en el repositorio | [E2b_20261222T153742Z.txt](E2b_20261222T153742Z.txt) | `19f1353` |  |
| E3 | Reserva creada, historial y SMS en Mailpit | [E3_20261222T155030Z.txt](E3_20261222T155030Z.txt) | `19f1353` |  |
| C1 | Cobertura y pruebas iniciales | [C1_20261222T162646Z.txt](C1_20261222T162646Z.txt) | `19f1353` |  |
| C2 | Errores iniciales de Ruff | [C2_20261222T162649Z.txt](C2_20261222T162649Z.txt) | `19f1353` |  |
| E4 | Línea base de SonarQube Cloud en main | [E4_20261222T163337Z.txt](E4_20261222T163337Z.txt) | `19f1353` |  |
| E5 | Hotspots, bus factor y complejidad ciclomática | [E5_20261222T163545Z.txt](E5_20261222T163545Z.txt) | `19f1353` |  |
| E6 | Suite inicial de caracterización: 29 casos en verde | [E6_20261223T145151Z.txt](E6_20261223T145151Z.txt) | `9fcb7b2` |  |
| E7a | Prueba de inyección SQL en rojo antes de corregir | [E7a_20261223T145804Z.txt](E7a_20261223T145804Z.txt) | `b1dd449` |  |
| E7b | Prueba de inyección SQL en verde tras la consulta parametrizada | [E7b_20261223T145955Z.txt](E7b_20261223T145955Z.txt) | `b1dd449` |  |
| E6 | Segunda ejecución E6: caracterización tras corregir SQL | [E6_20261223T145956Z.txt](E6_20261223T145956Z.txt) | `b1dd449` |  |
| E8 | Revisión de IA y auditoría estructural | [E8_revision-ia.md](E8_revision-ia.md) | — | https://github.com/AlexRose4/reservasalud/pull/14 |
| E9 | Refactorización por pasos y caracterización en verde sin el servicio heredado | [E9_20261223T220717Z.txt](E9_20261223T220717Z.txt) | `32eabd8` |  |
| E10a | Medición: cinco ejecuciones de cada suite | [E10a_20261223T221632Z.txt](E10a_20261223T221632Z.txt) | `2e90aaf` |  |
| E10b | Pruebas unitarias en verde con Docker parado | [E10b_20261223T221710Z.txt](E10b_20261223T221710Z.txt) | `2e90aaf` |  |
| E11a | Prueba de fuego: dos contratos rotos | [E11a_20261223T224727Z.txt](E11a_20261223T224727Z.txt) | `d4056bc` |  |
| E11b | Tres contratos de arquitectura cumplidos | [E11b_20261223T224733Z.txt](E11b_20261223T224733Z.txt) | `d4056bc` |  |
| E12a | G0: Gitleaks bloquea un secreto ficticio | [E12a_20261224T112533Z.txt](E12a_20261224T112533Z.txt) | `d4229d0` |  |
| E12b | G0: import-linter bloquea un import prohibido | [E12b_20261224T112618Z.txt](E12b_20261224T112618Z.txt) | `d4229d0` |  |
| E13 | G3: bloqueo sin aprobación y desbloqueo tras revisión de Code Owner | [E13_20261225T114423Z.txt](E13_20261225T114423Z.txt) | `834f5e4` | https://github.com/AlexRose4/reservasalud/pull/25 |
| E14a | G1: Semgrep bloquea tres hallazgos y posterior correccion en verde | [E14a_20261225T120326Z.txt](E14a_20261225T120326Z.txt) | `8d35f42` | https://github.com/AlexRose4/reservasalud/actions/runs/51578220162 |
| E14b | G3: proteccion obligatoria de main y aprobacion de Code Owner | [E14b_20261226T102906Z.txt](E14b_20261226T102906Z.txt) | `8d35f42` | https://github.com/AlexRose4/reservasalud/pull/25 |
| E14c | G1: regla propia Semgrep detecta SQL dinamico con import directo | [E14c_20261226T103354Z.txt](E14c_20261226T103354Z.txt) | `8d35f42` |  |
| E13a | G1: Trivy detecta dependencia vulnerable antes de la correccion | [E13a_20261226T105505Z.txt](E13a_20261226T105505Z.txt) | `8d35f42` | https://github.com/AlexRose4/reservasalud/actions/runs/51578220162 |
| E13b | G1: dependencias corregidas y cuatro controles en verde | [E13b_20261226T105508Z.txt](E13b_20261226T105508Z.txt) | `8d35f42` | https://github.com/AlexRose4/reservasalud/actions/runs/51580976358 |
| E13c | G1: Trivy bloquea cuatro vulnerabilidades HIGH en python-multipart | [E13c_20261226T105714Z.txt](E13c_20261226T105714Z.txt) | `8d35f42` | https://github.com/AlexRose4/reservasalud/actions/runs/51578220162 |
| E15 | Release v1.0.0 con notas y paquete de evidencias E004 | [E15_20261226T114125Z.txt](E15_20261226T114125Z.txt) | `de77c5d` | https://github.com/AlexRose4/reservasalud/releases/tag/v1.0.0 |
