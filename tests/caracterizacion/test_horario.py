
from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto", "codigo"),
    [
        pytest.param(7, 45, 422, id="07:45-antes-apertura"),
        pytest.param(8, 0, 201, id="08:00-apertura"),
        pytest.param(8, 15, 201, id="08:15-despues-apertura"),
        pytest.param(19, 15, 201, id="19:15-antes-cierre"),
        pytest.param(19, 30, 201, id="19:30-limite-cierre"),
        pytest.param(19, 45, 422, id="19:45-despues-cierre"),
        pytest.param(10, 10, 422, id="10:10-fuera-de-intervalo"),
    ],
)
def test_limites_horario(cliente, hora, minuto, codigo):
    inicio = dia_laborable(hora=hora, minuto=minuto)

    respuesta = cliente.post(
        "/citas",
        json=solicitud(inicio=inicio.isoformat()),
    )

    assert respuesta.status_code == codigo


def test_fin_de_semana_no_admite_reservas(cliente):
    dia = dia_laborable(dias_vista=14)
    sabado = dia + timedelta(days=5 - dia.weekday())

    respuesta = cliente.post(
        "/citas",
        json=solicitud(inicio=sabado.isoformat()),
    )

    assert respuesta.status_code == 422
    assert respuesta.json()["detail"] == "La consulta no abre en fin de semana"


def test_cardiologia_1930_termina_2015(cliente):
    inicio = dia_laborable(hora=19, minuto=30)

    respuesta = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )

    assert respuesta.status_code == 201
    assert respuesta.json()["fin"] == (
        inicio + timedelta(minutes=45)
    ).isoformat()
