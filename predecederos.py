# alimento.py
from producto import Producto

class Predecederos(Producto):
    """
    Subclase de Producto que representa productos alimenticios.
    Incluye fecha de caducidad como atributo adicional.
    """

    def __init__(self, nombre, precio, cantidad, fecha_caducidad):
        super().__init__(nombre, precio, cantidad)
        self.fecha_caducidad = fecha_caducidad

    def mostrar_informacion(self):
        print(f"[ALIMENTO] {self.nombre} - ${self.precio} x {self.cantidad} unidades (Caduca: {self.fecha_caducidad})")

    def calcular_valor_inventario(self):
        return self.precio * self.cantidad

    def to_dict(self):
        return {
            "tipo": "Alimento",
            "nombre": self.nombre,
            "precio": self.precio,
            "cantidad": self.cantidad,
            "fecha_caducidad": self.fecha_caducidad
        }