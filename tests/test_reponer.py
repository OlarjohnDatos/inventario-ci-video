from inventario import Inventario


def test_reponer_lo_que_falta():
    inv = Inventario()
    inv.agregar("sensor", 3, 10000)
    assert inv.unidades_para_reponer("sensor", 10) == 7


def test_reponer_cero_si_sobra():
    inv = Inventario()
    inv.agregar("sensor", 12, 10000)
    assert inv.unidades_para_reponer("sensor", 10) == 0


def test_reponer_producto_nuevo():
    inv = Inventario()
    assert inv.unidades_para_reponer("relé", 5) == 5
