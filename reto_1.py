
# para el reto 1 decidi hacer un ejercicio muy parecido al ultimo que realizamos pero cambiando el tema de estudiantes por algo relacionado a registrar productos

inventario = []

def registro_producto():
    print("\n Registrar nuevo producto")
    nombre = input("Nombre del producto: ").strip().title()
    cantidad = int(input("Cantidad del producto: "))
    precio = float(input("Precio del producto: "))
    
    producto = {"nombre": nombre, "cantidad": cantidad, "precio": precio}
    inventario.append(producto)
    print(f"El producto '{nombre}' se ha registrado con exito.")
    
def mostrar_productos():
    print("\n Inventario actual de productos: ")
    if not inventario:
        print("El inventario esta vacio.")
    else:
        # la funcion del enumerate es mostrar el numero de indice en el mensaje
        for i, p in enumerate(inventario, 1):
            print(f"{i}. {p['nombre']} - Stock: {p['cantidad']} - Precio: ${p['precio']}")
            
def buscar_producto():
    print("\n Buscar Producto ")
    nombre_buscar = input("Ingrese el nombre del producto a buscar: ").strip().lower()
    
    encontrados = [p for p in inventario if nombre_buscar in p[e"nombr"].lower()]
    
    if encontrados:
        print(f"\n Se encontraron {len(encontrados)} resultados:")
        for p in encontrados:
            print(f"Producto: {p['nombre']} - Stock: {p['cantidad']} - Precio: ${p['precio']}")
    else:
        print("No se encontró ningún producto con ese nombre.")
        
def menu():
    while True:
        print("\n=== SISTEMA DE INVENTARIO ===")
        print("1. Registrar producto")
        print("2. Ver inventario")
        print("3. Buscar producto")
        print("4. Salir")
        
        opcion = input("Selecciona una opción (1-5): ")

        if opcion == "1":
            registro_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            buscar_producto()
        elif opcion == "4":
            print("¡Hasta luego! por la sombrita")
            break
        else:
            print("⚠️ Opción no válida, intenta de nuevo.")

def main():
    menu()

if __name__ == "__main__":
    main()          
            
            




