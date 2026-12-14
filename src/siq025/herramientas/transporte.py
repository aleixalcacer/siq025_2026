"""Módulo 2 · sesión 8: problema de transporte."""

from siq025 import abastecimiento
from siq025.contexto import calcular, herramienta


@herramienta
def transporte() -> dict:
    """Problema de transporte: flujos origen-destino de coste mínimo del abastecimiento."""
    return calcular(abastecimiento.transporte)