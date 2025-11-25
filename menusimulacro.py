
from Definiciones import *

def menu_principal():
    print("\n1. Gestión de la carrera")
    print("2. Consultas")
    print("3. Salir")
    opcion_texto = input("Seleccione una opción: ")
    return int(opcion_texto)


def menu_1():
    print("\n1. Registrar paloma")
    print("2. Registrar tiempo de llegada")
    print("3. Volver")
    opcion_texto = input("Seleccione una opción: ")
    return int(opcion_texto)

def caso1():
    seguir = True
    while seguir == True:
        eleccion = menu_1()

        match eleccion:
            case 1:
                crear_paloma()
            case 2:
                registrar_tiempo()
            case 3:
                print("Volviendo.")
                seguir = False
            case _:
                print("Opción inválida.")

def caso2():
    mostrar_palomas()
    consultar_por_anilla()
    top_velocidad()