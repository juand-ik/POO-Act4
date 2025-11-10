# ropa.py
from producto import Producto

class Ropa(Producto):
    """
    Subclase de Producto que representa artículos de vestir.
    Incluye talla y material como atributos adicionales.
    """

    def __init__(self, nombre, precio, cantidad, talla, material):
        super().__init__(nombre, precio, cantidad)
        self.talla = talla
        self.material = material

    def mostrar_informacion(self):
        print(f"[ROPA] {self.nombre} - ${self.precio} x {self.cantidad} unidades (Talla: {self.talla}, Material: {self.material})")

    def calcular_valor_inventario(self):
        return self.precio * self.cantidad

    def to_dict(self):
        return {
            "tipo": "Ropa",
            "nombre": self.nombre,
            "precio": self.precio,
            "cantidad": self.cantidad,
            "talla": self.talla,
            "material": self.material
        }
