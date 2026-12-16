"""Módulo 2 · sesión 9: camino crítico como programa lineal."""

from siq025 import planificacion
from siq025.contexto import calcular, herramienta


@herramienta
def camino_critico() -> dict:
    """Camino crítico: duración del proyecto, ES/EF/LS/LF, holguras y actividades críticas."""
    return calcular(planificacion.camino_critico)

