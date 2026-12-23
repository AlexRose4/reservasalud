
from tests.caracterizacion.conftest import solicitud


def test_historial_no_es_vulnerable_a_inyeccion_sql(cliente):
    reserva = cliente.post(
        "/citas",
        json=solicitud(telefono="+34600111222"),
    )

    assert reserva.status_code == 201

    respuesta = cliente.get("/pacientes/x' OR '1'='1/citas")

    assert respuesta.status_code == 200
    assert respuesta.json() == []
