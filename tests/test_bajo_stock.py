from inventario import Inventario


def test_bajo_stock_lista_productos_escasos():
    inv = Inventario()
    inv.agregar("motor", 1, 50000)
    inv.agregar("led", 40, 500)
    inv.agregar("cable", 3, 1200)
    assert inv.bajo_stock(5) == ["cable", "motor"]
