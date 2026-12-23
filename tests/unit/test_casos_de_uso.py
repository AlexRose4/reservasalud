"""Pruebas de los casos de uso sin base de datos ni servicios externos."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import CancelarCita, ConsultarHistorial, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9, 0)
LUNES_10 = "2026-11-30T10:00:00"


@pytest.fixture
def repo():
    return RepositorioEnMemoria()


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def reservar(repo, espia):
    return ReservarCita(repo, espia, RelojFijo(AHORA))


def test_reserva_asigna_primer_profesional_y_notifica(reservar, espia):
    cita = reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10)

    assert (cita.id, cita.profesional.nombre) == (1, "Dr. Pablo Santos")
    assert cita.fin == datetime(2026, 11, 30, 10, 30)
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segunda_reserva_asigna_otro_profesional(reservar):
    reservar("Paciente Uno", "600111222", "dermatologia", LUNES_10)
    segunda = reservar("Paciente Dos", "600111333", "dermatologia", LUNES_10)

    assert segunda.profesional.id == 5


def test_sin_profesionales_libres_no_envia_sms(espia):
    repo_vacio = RepositorioEnMemoria(profesionales=[])
    caso = ReservarCita(repo_vacio, espia, RelojFijo(AHORA))

    with pytest.raises(SinDisponibilidad, match="No hay profesionales libres"):
        caso("Paciente Uno", "600111222", "dermatologia", LUNES_10)

    assert espia.enviados == []


def test_especialidad_desconocida_no_envia_sms(reservar, espia):
    with pytest.raises(DatosNoValidos, match="Especialidad desconocida"):
        reservar("Paciente Uno", "600111222", "traumatologia", LUNES_10)

    assert espia.enviados == []


def test_historial_normaliza_telefono_y_muestra_cita(reservar, repo):
    reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10)

    historial = ConsultarHistorial(repo)("600 111 222")

    assert len(historial) == 1
    assert historial[0].telefono == "600111222"


def test_cancelar_cita_inexistente():
    caso = CancelarCita(RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(AHORA))

    with pytest.raises(CitaNoEncontrada, match="La cita no existe"):
        caso(999)


def test_cancelar_cita_pasada(repo, espia):
    reserva = ReservarCita(repo, espia, RelojFijo(AHORA))
    cita = reserva("Paciente Uno", "600111222", "dermatologia", LUNES_10)

    caso = CancelarCita(
        repo,
        espia,
        RelojFijo(cita.inicio + timedelta(minutes=1)),
    )

    with pytest.raises(OperacionNoPermitida, match="La cita ya ha pasado"):
        caso(cita.id)


@pytest.mark.parametrize(
    ("minutos_antes", "permitida"),
    [
        pytest.param(24 * 60 + 1, True, id="24h01-permitida"),
        pytest.param(24 * 60, True, id="24h-exactas-permitida"),
        pytest.param(24 * 60 - 1, False, id="23h59-rechazada"),
    ],
)
def test_limite_cancelacion_24_horas(repo, espia, minutos_antes, permitida):
    reserva = ReservarCita(repo, espia, RelojFijo(AHORA))
    cita = reserva("Paciente Uno", "600111222", "dermatologia", LUNES_10)

    reloj = RelojFijo(cita.inicio - timedelta(minutes=minutos_antes))
    cancelar = CancelarCita(repo, espia, reloj)

    if permitida:
        cancelar(cita.id)
        assert repo.obtener(cita.id).estado == "cancelada"
        assert len(espia.enviados) == 2
        assert espia.enviados[-1][1] == "Cita cancelada"
    else:
        with pytest.raises(
            OperacionNoPermitida,
            match="Solo se puede cancelar con 24 horas de antelación",
        ):
            cancelar(cita.id)

        assert repo.obtener(cita.id).estado == "activa"
        assert len(espia.enviados) == 1
