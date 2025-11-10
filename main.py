# main.py
from electronico import Electronico
from predecederos import Predecederos
from ropa import Ropa
from inventario import Inventario

def main():
    """
    Metodo inicial y principal que invoca los metodos de otras clases(productos)
    Realiza una lectura y escritura del inventario en JSON, se utiliza un archivo que actua como base de datos
    """

    # Carga el inventario desde un archivo json
    inventario = Inventario.cargar_desde_json("inventario.json")

    if not inventario:
        # Si el producto no existe, crear nuevos productos
        laptop = Electronico("Macbook Pro M3 Apple", 15000, 5, 24)
        leche = Predecederos("Leche de almendras", 25, 100, "2025-02-15")
        camisa = Ropa("Camisa de algodón", 350, 20, "M", "Algodón")
        inventario = [laptop, leche, camisa]

    # Muestra el lista de los productos, aquí se hace uso de polimorfismo
    print("\n=== INVENTARIO ACTUAL ===")
    valor_total = 0
    for producto in inventario:
        producto.mostrar_informacion()
        valor_total += producto.calcular_valor_inventario()

    print(f"\nValor total del inventario: ${valor_total}")

    # Guardar en JSON
    Inventario.guardar_en_json("inventario.json", inventario)

if __name__ == "__main__":
    main()
