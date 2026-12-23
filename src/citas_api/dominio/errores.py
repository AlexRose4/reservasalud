
"""Errores propios del dominio, independientes de HTTP."""


class ErrorDeDominio(Exception):
    """Error general de las reglas de negocio."""


class DatosNoValidos(ErrorDeDominio):
    """Una solicitud no cumple las validaciones."""


class SinDisponibilidad(ErrorDeDominio):
    """No hay profesionales disponibles."""


class CitaNoEncontrada(ErrorDeDominio):
    """La cita solicitada no existe."""


class OperacionNoPermitida(ErrorDeDominio):
    """La operación no está permitida para esta cita."""
