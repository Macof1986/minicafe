import os
from database import crear_tablas, ingresar_paquetes, ingresar_ventas, reporte_diario


# Aqui incio la base de datos

crear_tablas()
ingresar_paquetes()
ingresar_ventas()

os.system('cls' if os.name == 'nt' else 'clear')

# Se crea el menu
print(r"""
                     ( (
                      ) )
                   ........
                   |      |]
                   \      /  
                    `----'
    ========================================
    ☕       B I E N V E N I D O S        ☕
                        A
                 M I N I C A F E
    ========================================
""")
input("Presiona Enter para entrar al sistema...")
while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("========================================")
    print("      MENÚ DE OPERACIONES - MINICAFE    ")
    print("========================================")
    print("1. Sistema de ventas")
    print("2. Reporte diario")
    print("3. Salir")
    print("----------------------------------------")
    while True:
        opcion = input("Selecciona una opción (1, 2 o 3): ")

        if opcion in ["1", "2", "3"]:
            break

        else:
            print("Entrada no válida. Por favor, escribe 1, 2 o 3.")

    # Se crean lo que realizara cada opcion seleccionada
    match opcion:
        case "1":
            print("\n--- Entrando al Sistema de Ventas ---")
            while True:
                entrada = input("Escribe 'cancelar' para volver al menú: ")

                if entrada.lower() == "cancelar":
                    break

        case "2":
            print("\n--- Entrando al Reporte Diario ---")
            reporte_diario()
            input("\nPresiona Enter para volver...")

        case "3":
            print("\nSaliendo del sistema...")
            break
