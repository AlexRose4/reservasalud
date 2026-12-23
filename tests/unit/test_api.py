"""Pruebas de la API con dobles, sin PostgreSQL ni Mailpit."""

from datetime import datetime

from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9, 0)


def crear_cliente() -> TestClient:
    dependencias = Dependencias(
        repo=RepositorioEnMemoria(),
        notificador=NotificadorEspia(),
        reloj=RelojFijo(AHORA),
    )
    return TestClient(crear_app(dependencias))


def test_api_cita_inexistente_devuelve_404():
    with crear_cliente() as cliente:
        respuesta = cliente.delete("/citas/999")

    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "La cita no existe"}


def test_api_especialidad_desconocida_devuelve_422():
    with crear_cliente() as cliente:
        respuesta = cliente.post(
            "/citas",
            json={
                "paciente": "Paciente Uno",
                "telefono": "600111222",
                "especialidad": "traumatologia",
                "inicio": "2026-11-30T10:00:00",
            },
        )

    assert respuesta.status_code == 422
    assert respuesta.json() == {"detail": "Especialidad desconocida"}


def test_api_reserva_valida_devuelve_201():
    with crear_cliente() as cliente:
        respuesta = cliente.post(
            "/citas",
            json={
                "paciente": "Paciente Uno",
                "telefono": "600111222",
                "especialidad": "dermatologia",
                "inicio": "2026-11-30T10:00:00",
            },
        )

    assert respuesta.status_code == 201
    assert respuesta.json()["profesional"] == "Dr. Pablo Santos"
    assert respuesta.json()["id"] == 1
