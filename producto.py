# producto.py
from abc import ABC, abstractmethod

class Producto(ABC):
    """
    Esta es la clase base con mayor abstracción, en esta se define los atributos y métodos comunes
    a todos los productos del inventario.
    """

    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    @abstractmethod
    def mostrar_informacion(self):
        """Método para mostrar información detallada del producto."""
        pass

    @abstractmethod
    def calcular_valor_inventario(self):
        """Método para calcular el valor total en inventario."""
        pass

    @abstractmethod
    def to_dict(self):
        """Retorna un json/objeto en un diccionario para guardarlo."""
        pass
