import pytest
from pydantic import ValidationError

from siq025.modelo import Actividad, cargar


@pytest.mark.parametrize("campo", ["duracion", "reduccion_max"])
def test_rechaza_duraciones_negativas(campo):
    datos = {"id": "A", "duracion": 1, campo: -1}

    with pytest.raises(ValidationError):
        Actividad(**datos)


def test_actividad_admite_duracion_cero_y_aplica_valores_por_defecto():
    actividad = Actividad(id="A", duracion=0)

    assert actividad.duracion == 0
    assert actividad.precedentes == []
    assert actividad.reduccion_max == 0
    assert actividad.nombre is None


def test_cargar_propaga_error_si_una_actividad_no_es_valida(tmp_path):
    ruta = tmp_path / "proyecto.yaml"
    ruta.write_text(
        "nombre: Prueba\nactividades:\n  - id: A\n    duracion: -1\n",
        encoding="utf-8",
    )

    with pytest.raises(ValidationError):
        cargar(ruta)
