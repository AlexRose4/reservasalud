"""Adaptador de persistencia de citas mediante SQLAlchemy."""

from dataclasses import replace

from sqlalchemy import Engine, text

from citas_api.dominio.modelos import Cita, Profesional

PROFESIONALES = [
    ("Dra. Lucía Ferrer", "cardiologia"),
    ("Dr. Andrés Molina", "cardiologia"),
    ("Dra. Carmen Ibáñez", "cardiologia"),
    ("Dr. Pablo Santos", "dermatologia"),
    ("Dra. Elena Vidal", "dermatologia"),
    ("Dr. Javier Ortega", "medicina_general"),
    ("Dra. Nuria Campos", "medicina_general"),
    ("Dr. Sergio Prieto", "medicina_general"),
]

_CITA_POR_ID = text(
    "SELECT c.id, c.paciente, c.telefono, c.especialidad, "
    "c.inicio, c.fin, c.estado, "
    "p.id AS pid, p.nombre AS pnombre, p.especialidad AS pesp "
    "FROM citas c JOIN profesionales p ON p.id = c.profesional_id "
    "WHERE c.id = :id"
)

_CITAS_ACTIVAS = text(
    "SELECT c.id, c.paciente, c.telefono, c.especialidad, "
    "c.inicio, c.fin, c.estado, "
    "p.id AS pid, p.nombre AS pnombre, p.especialidad AS pesp "
    "FROM citas c JOIN profesionales p ON p.id = c.profesional_id "
    "WHERE c.profesional_id = :id AND c.estado = 'activa' "
    "ORDER BY c.inicio, c.id"
)

_HISTORIAL = text(
    "SELECT c.id, c.paciente, c.telefono, c.especialidad, "
    "c.inicio, c.fin, c.estado, "
    "p.id AS pid, p.nombre AS pnombre, p.especialidad AS pesp "
    "FROM citas c JOIN profesionales p ON p.id = c.profesional_id "
    "WHERE c.telefono = :telefono ORDER BY c.inicio, c.id"
)


def _convertir_cita(fila) -> Cita:
    profesional = Profesional(
        id=fila.pid,
        nombre=fila.pnombre,
        especialidad=fila.pesp,
    )
    return Cita(
        id=fila.id,
        profesional=profesional,
        paciente=fila.paciente,
        telefono=fila.telefono,
        especialidad=fila.especialidad,
        inicio=fila.inicio,
        fin=fila.fin,
        estado=fila.estado,
    )


class RepositorioCitasSQL:
    def __init__(self, engine: Engine):
        self._engine = engine

    def crear_esquema(self) -> None:
        with self._engine.begin() as conn:
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS profesionales ("
                    " id SERIAL PRIMARY KEY, nombre TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL)"
                )
            )
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS citas ("
                    " id SERIAL PRIMARY KEY,"
                    " profesional_id INTEGER NOT NULL REFERENCES profesionales(id),"
                    " paciente TEXT NOT NULL, telefono TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL, inicio TIMESTAMP NOT NULL,"
                    " fin TIMESTAMP NOT NULL, estado TEXT NOT NULL DEFAULT 'activa')"
                )
            )

            total = conn.execute(text("SELECT count(*) FROM profesionales")).scalar()

            if total == 0:
                for nombre, especialidad in PROFESIONALES:
                    conn.execute(
                        text(
                            "INSERT INTO profesionales (nombre, especialidad)"
                            " VALUES (:nombre, :especialidad)"
                        ),
                        {"nombre": nombre, "especialidad": especialidad},
                    )

    def profesionales_de(self, especialidad: str) -> list[Profesional]:
        with self._engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT id, nombre, especialidad FROM profesionales "
                    "WHERE especialidad = :especialidad ORDER BY id"
                ),
                {"especialidad": especialidad},
            ).all()

        return [Profesional(fila.id, fila.nombre, fila.especialidad) for fila in filas]

    def citas_activas_de(self, profesional_id: int) -> list[Cita]:
        with self._engine.connect() as conn:
            filas = conn.execute(_CITAS_ACTIVAS, {"id": profesional_id}).all()

        return [_convertir_cita(fila) for fila in filas]

    def guardar(self, cita: Cita) -> Cita:
        with self._engine.begin() as conn:
            nuevo_id = conn.execute(
                text(
                    "INSERT INTO citas "
                    "(profesional_id, paciente, telefono, especialidad, inicio, fin) "
                    "VALUES (:profesional, :paciente, :telefono, "
                    ":especialidad, :inicio, :fin) RETURNING id"
                ),
                {
                    "profesional": cita.profesional.id,
                    "paciente": cita.paciente,
                    "telefono": cita.telefono,
                    "especialidad": cita.especialidad,
                    "inicio": cita.inicio,
                    "fin": cita.fin,
                },
            ).scalar_one()

        return replace(cita, id=nuevo_id)

    def obtener(self, cita_id: int) -> Cita | None:
        with self._engine.connect() as conn:
            fila = conn.execute(_CITA_POR_ID, {"id": cita_id}).first()

        return None if fila is None else _convertir_cita(fila)

    def actualizar(self, cita: Cita) -> None:
        with self._engine.begin() as conn:
            conn.execute(
                text("UPDATE citas SET estado = :estado WHERE id = :id"),
                {"estado": cita.estado, "id": cita.id},
            )

    def historial(self, telefono: str) -> list[Cita]:
        with self._engine.connect() as conn:
            filas = conn.execute(_HISTORIAL, {"telefono": telefono}).all()

        return [_convertir_cita(fila) for fila in filas]
