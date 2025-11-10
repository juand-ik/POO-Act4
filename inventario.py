# inventario.py
import json
from electronico import Electronico
from predecederos import Predecederos
from ropa import Ropa

class Inventario:
    """
    Esta clase se encarga de la gestión del inventario en el JSON.
    Guardar y Cargar productos de distintas archivos y clases, asi aplicnado el uso de polimorfismo.
    """

    @staticmethod
    def guardar_en_json(nombre_archivo, productos):
        """
        Guarda la lista de productos en un JSON.
        """
        data = [p.to_dict() for p in productos]
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"Inventario guardado en {nombre_archivo}")

    @staticmethod
    def cargar_desde_json(nombre_archivo):
        """
        Carga los productos desde un JSON y reconstruye los objetos
        de sus clases correspondientes usando polimorfismo.
        """
        productos = []
        try:
            with open(nombre_archivo, "r", encoding="utf-8") as f:
                data = json.load(f)
                for item in data:
                    tipo = item.get("tipo")
                    if tipo == "Electronico":
                        productos.append(Electronico(item["nombre"], item["precio"], item["cantidad"], item["garantia"]))
                    elif tipo == "Alimento":
                        productos.append(Predecederos(item["nombre"], item["precio"], item["cantidad"], item["fecha_caducidad"]))
                    elif tipo == "Ropa":
                        productos.append(Ropa(item["nombre"], item["precio"], item["cantidad"], item["talla"], item["material"]))
            print(f"Inventario cargado desde {nombre_archivo}")
        except FileNotFoundError:
            print("Archivo no encontrado. Se creará uno nuevo.")
        return productos
