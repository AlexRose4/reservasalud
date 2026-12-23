
from datetime import datetime, timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)

    respuesta = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )

    assert respuesta.status_code == 201
    assert respuesta.json()["fin"] == inicio.replace(minute=45).isoformat()
    assert respuesta.json()["profesional"] == "Dra. Lucía Ferrer"


def test_segunda_reserva_asigna_otro_profesional(cliente):
    inicio = dia_laborable(hora=10).isoformat()
    datos = solicitud(especialidad="cardiologia", inicio=inicio)

    primera = cliente.post("/citas", json=datos)
    segunda = cliente.post("/citas", json=datos)

    assert primera.status_code == 201
    assert segunda.status_code == 201
    assert primera.json()["profesional"] == "Dra. Lucía Ferrer"
    assert segunda.json()["profesional"] == "Dr. Andrés Molina"


def test_dermatologia_sin_profesionales_libres(cliente):
    inicio = dia_laborable(hora=10).isoformat()
    datos = solicitud(inicio=inicio)

    primera = cliente.post("/citas", json=datos)
    segunda = cliente.post("/citas", json=datos)
    tercera = cliente.post("/citas", json=datos)

    assert primera.status_code == 201
    assert segunda.status_code == 201
    assert tercera.status_code == 409
    assert tercera.json()["detail"] == "No hay profesionales libres"


def test_telefono_con_espacios_se_normaliza(cliente, buzon_sms):
    respuesta = cliente.post(
        "/citas",
        json=solicitud(telefono="+34 600 111 222"),
    )

    assert respuesta.status_code == 201
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 1
    assert mensajes[0]["para"] == "34600111222@sms.reservasalud.test"



@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        pytest.param(
            {"especialidad": "traumatologia"},
            "Especialidad desconocida",
            id="especialidad-desconocida",
        ),
        pytest.param(
            {"paciente": ""},
            "Faltan datos del paciente",
            id="paciente-vacio",
        ),
        pytest.param(
            {"telefono": "123"},
            "Teléfono no válido",
            id="telefono-corto",
        ),
        pytest.param(
            {"telefono": "600-111-222"},
            "Teléfono no válido",
            id="telefono-con-guiones",
        ),
        pytest.param(
            {"inicio": "fecha-incorrecta"},
            "Fecha no válida",
            id="fecha-invalida",
        ),
        pytest.param(
            {
                "inicio": (
                    datetime.now() - timedelta(days=1)
                ).replace(hour=10, minute=0, second=0, microsecond=0).isoformat()
            },
            "No se puede reservar en el pasado",
            id="fecha-pasada",
        ),
    ],
)
def test_datos_no_validos_devuelven_422_sin_sms(
    cliente, buzon_sms, cambios, detalle
):
    respuesta = cliente.post("/citas", json=solicitud(**cambios))

    assert respuesta.status_code == 422
    assert respuesta.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_sms_confirmacion_contiene_texto_exacto(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)

    respuesta = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )

    assert respuesta.status_code == 201
    cita = respuesta.json()
    mensajes = buzon_sms.mensajes()

    assert len(mensajes) == 1
    assert mensajes[0]["asunto"] == "Cita confirmada"
    assert mensajes[0]["texto"] == (
        f"ReservaSalud: cita de cardiologia el {inicio:%d/%m/%Y} "
        f"a las {inicio:%H:%M} con {cita['profesional']}. "
        f"Ref. {cita['id']}"
    )


def test_citas_solapadas_a_1000_y_1015(cliente):
    dia = dia_laborable(hora=10)
    segunda_hora = dia + timedelta(minutes=15)

    primera = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=dia.isoformat(),
        ),
    )
    segunda = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=segunda_hora.isoformat(),
        ),
    )

    assert primera.status_code == 201
    assert segunda.status_code == 201

    # El sistema heredado solo compara horas de inicio iguales.
    # Por eso asigna al mismo profesional las dos citas solapadas.
    assert primera.json()["profesional"] == segunda.json()["profesional"]
