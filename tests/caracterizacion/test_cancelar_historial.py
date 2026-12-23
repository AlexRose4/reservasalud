
from datetime import timedelta

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cancelar_cita_envia_sms(cliente, buzon_sms):
    inicio = dia_laborable(dias_vista=7)
    cita = cliente.post(
        "/citas", json=solicitud(inicio=inicio.isoformat())
    ).json()

    respuesta = cliente.delete(f"/citas/{cita['id']}")

    assert respuesta.status_code == 204
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 2
    assert mensajes[1]["asunto"] == "Cita cancelada"
    assert mensajes[1]["para"] == "34600111222@sms.reservasalud.test"
    assert mensajes[1]["texto"] == (
        f"ReservaSalud: se ha cancelado su cita de dermatologia "
        f"del {inicio:%d/%m/%Y} a las {inicio:%H:%M}. Ref. {cita['id']}"
    )


def test_cancelar_dos_veces_devuelve_409(cliente):
    cita = cliente.post("/citas", json=solicitud()).json()

    primera = cliente.delete(f"/citas/{cita['id']}")
    segunda = cliente.delete(f"/citas/{cita['id']}")

    assert primera.status_code == 204
    assert segunda.status_code == 409
    assert segunda.json() == {"detail": "La cita ya estaba cancelada"}


def test_cancelar_cita_inexistente_devuelve_404(cliente):
    respuesta = cliente.delete("/citas/99999")

    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "La cita no existe"}


def test_cancelar_libera_hueco(cliente):
    inicio = dia_laborable(hora=10).isoformat()
    datos = solicitud(inicio=inicio)

    primera = cliente.post("/citas", json=datos)
    cancelacion = cliente.delete(f"/citas/{primera.json()['id']}")
    segunda = cliente.post("/citas", json=datos)

    assert primera.status_code == 201
    assert cancelacion.status_code == 204
    assert segunda.status_code == 201
    assert segunda.json()["profesional"] == primera.json()["profesional"]


def test_historial_ordenado_y_con_estado(cliente):
    temprano = dia_laborable(hora=9)
    tarde = temprano + timedelta(hours=2)

    cliente.post("/citas", json=solicitud(inicio=tarde.isoformat()))
    segunda = cliente.post(
        "/citas", json=solicitud(inicio=temprano.isoformat())
    )
    cliente.delete(f"/citas/{segunda.json()['id']}")

    respuesta = cliente.get("/pacientes/+34600111222/citas")

    assert respuesta.status_code == 200
    historial = respuesta.json()
    assert len(historial) == 2
    assert [c["inicio"] for c in historial] == [
        temprano.isoformat(),
        tarde.isoformat(),
    ]
    assert [c["estado"] for c in historial] == ["cancelada", "activa"]


def test_historial_sin_citas_devuelve_lista_vacia(cliente):
    respuesta = cliente.get("/pacientes/699999999/citas")

    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_especialidades_y_duraciones(cliente):
    respuesta = cliente.get("/especialidades")

    assert respuesta.status_code == 200
    assert respuesta.json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]
