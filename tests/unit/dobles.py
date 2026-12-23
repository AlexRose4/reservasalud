"""Dobles para probar los casos de uso sin Docker.

Fake: repositorio en memoria.
Spy: registra las notificaciones.
Stub: devuelve una hora fija.
"""

from dataclasses import replace
from datetime import datetime

from citas_api.dominio.modelos import Cita, Profesional

PROFESIONALES = [
    Profesional(1, "Dra. Lucía Ferrer", "cardiologia"),
    Profesional(2, "Dr. Andrés Molina", "cardiologia"),
    Profesional(4, "Dr. Pablo Santos", "dermatologia"),
    Profesional(5, "Dra. Elena Vidal", "dermatologia"),
]


class RepositorioEnMemoria:
    """Fake que guarda las citas en un diccionario."""

    def __init__(self, profesionales: list[Profesional] | None = None):
        self._profesionales = PROFESIONALES if profesionales is None else profesionales
        self._citas: dict[int, Cita] = {}
        self._siguiente_id = 1

    def profesionales_de(self, especialidad: str) -> list[Profesional]:
        return [p for p in self._profesionales if p.especialidad == especialidad]

    def citas_activas_de(self, profesional_id: int) -> list[Cita]:
        return [
            cita
            for cita in self._citas.values()
            if cita.profesional.id == profesional_id and cita.estado == "activa"
        ]

    def guardar(self, cita: Cita) -> Cita:
        guardada = replace(cita, id=self._siguiente_id)
        self._citas[self._siguiente_id] = guardada
        self._siguiente_id += 1
        return guardada

    def obtener(self, cita_id: int) -> Cita | None:
        return self._citas.get(cita_id)

    def actualizar(self, cita: Cita) -> None:
        if cita.id is None or cita.id not in self._citas:
            raise ValueError("La cita no existe en el repositorio")
        self._citas[cita.id] = cita

    def historial(self, telefono: str) -> list[Cita]:
        return sorted(
            (cita for cita in self._citas.values() if cita.telefono == telefono),
            key=lambda cita: cita.inicio,
        )


class NotificadorEspia:
    """Spy que registra los mensajes sin enviarlos."""

    def __init__(self):
        self.enviados: list[tuple[str, str, str]] = []

    def enviar(self, telefono: str, asunto: str, texto: str) -> None:
        self.enviados.append((telefono, asunto, texto))


class RelojFijo:
    """Stub para controlar la fecha y hora de las pruebas."""

    def __init__(self, momento: datetime):
        self.momento = momento

    def ahora(self) -> datetime:
        return self.momento
