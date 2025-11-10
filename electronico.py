# electronico.py
from producto import Producto

class Electronico(Producto):
    """
    Clase derivada de Producto que representa artículos electrónicos.
    Ejemplo: teléfonos, laptops, televisores, etc.
    """

    def __init__(self, nombre, precio, cantidad, garantia):
        super().__init__(nombre, precio, cantidad)
        self.garantia = garantia  # en meses

    def mostrar_informacion(self):
        print(f"[ELECTRÓNICO] {self.nombre} - ${self.precio} x {self.cantidad} unidades (Garantía: {self.garantia} meses)")

    def calcular_valor_inventario(self):
        return self.precio * self.cantidad

    def to_dict(self):
        """Convierte el objeto en diccionario para serialización JSON."""
        return {
            "tipo": "Electronico",
            "nombre": self.nombre,
            "precio": self.precio,
            "cantidad": self.cantidad,
            "garantia": self.garantia
        }
