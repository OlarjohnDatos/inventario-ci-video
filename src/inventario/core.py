"""Lógica de negocio mínima: un inventario de productos en memoria."""


class StockInsuficiente(Exception):
    """Se intenta retirar más unidades de las disponibles."""


class Inventario:
    def __init__(self):
        self._productos = {}  # nombre -> {"cantidad": int, "precio": float}

    def agregar(self, nombre: str, cantidad: int, precio: float) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        producto = self._productos.setdefault(nombre, {"cantidad": 0, "precio": precio})
        producto["cantidad"] += cantidad
        producto["precio"] = precio

    def retirar(self, nombre: str, cantidad: int) -> None:
        disponible = self.cantidad(nombre)
        if cantidad > disponible:
            raise StockInsuficiente(f"Solo hay {disponible} unidades de {nombre}")
        self._productos[nombre]["cantidad"] -= cantidad

    def cantidad(self, nombre: str) -> int:
        return self._productos.get(nombre, {"cantidad": 0})["cantidad"]

    def valor_total(self) -> float:
        return round(sum(p["cantidad"] * p["precio"] for p in self._productos.values()), 2)

    def como_dict(self) -> dict:
        return {nombre: dict(datos) for nombre, datos in self._productos.items()}

    def aplicar_descuento(self, nombre: str, porcentaje: float) -> None:
        """Rebaja el precio de un producto en el porcentaje indicado (0 a 100)."""
        if not 0 <= porcentaje <= 100:
            raise ValueError("El porcentaje debe estar entre 0 y 100")
        precio = self._productos[nombre]["precio"]
        self._productos[nombre]["precio"] = round(precio * (1 - porcentaje / 100), 2)

    def bajo_stock(self, minimo: int) -> list:
        """Nombres de los productos con menos unidades que el mínimo, en orden alfabético."""
        return sorted(n for n, p in self._productos.items() if p["cantidad"] < minimo)

    def unidades_para_reponer(self, nombre: str, objetivo: int) -> int:
        """Unidades que hay que comprar para llegar al objetivo (0 si ya hay suficientes)."""
        return max(0, objetivo - self.cantidad(nombre))
