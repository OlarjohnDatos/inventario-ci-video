import pytest

from inventario import Inventario


def test_descuento_rebaja_el_precio():
    inv = Inventario()
    inv.agregar("sensor", 2, 10000)
    inv.aplicar_descuento("sensor", 15)
    assert inv.como_dict()["sensor"]["precio"] == 8500


def test_descuento_fuera_de_rango():
    inv = Inventario()
    inv.agregar("sensor", 2, 10000)
    with pytest.raises(ValueError):
        inv.aplicar_descuento("sensor", 120)
