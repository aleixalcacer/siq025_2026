"""Servidor MCP (stdio) de SIQ025. Las herramientas viven una por fichero en `siq025/herramientas/`."""

from siq025 import herramientas  # noqa: F401  (al importarlo, registra todas las herramientas)
from siq025.contexto import mcp


def main():
    mcp.run()


if __name__ == "__main__":
    main()
