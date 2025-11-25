from menusimulacro import *

eleccion = 0
while eleccion != 3:
    eleccion = menu_principal()
    match eleccion:
        case 1:
            caso1()
        case 2:
            caso2()
        case 3:
            print("Saliendo del programa.")
        case _:
            print("Opción inválida.")