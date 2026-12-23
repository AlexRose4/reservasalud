
"""Punto de entrada de la API de ReservaSalud."""

from citas_api.api.app import crear_app, dependencias_de_produccion

app = crear_app(dependencias_de_produccion())
