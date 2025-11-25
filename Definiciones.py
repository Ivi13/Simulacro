
DISTANCIA_KM = 120
palomas = {}

def crear_paloma():

    anilla = input("Anilla: ")
    while anilla == "":
        print("No puede estar vacía.")
        anilla = input("Anilla: ")
    if anilla in palomas:
        print("Ya existe una paloma con esa anilla.")
        return
    nombre = input("Nombre: ")
    while nombre == "":
        print("No puede estar vacío.")
        nombre = input("Nombre: ")
    propietario = input("Propietario: ")
    while propietario == "":
        print("No puede estar vacío.")
        propietario = input("Propietario: ")
    palomas[anilla] = {
        "nombre": nombre,
        "propietario": propietario,
        "tiempo": None,
        "velocidad": None
    }
    print("Paloma registrada correctamente.")

def registrar_tiempo():
    anilla = input("Anilla: ")
    if anilla not in palomas:
        print("La paloma no existe.")
        return
    tiempo_texto = input("Tiempo en minutos: ")
    tiempo = float(tiempo_texto)
    palomas[anilla]["tiempo"] = tiempo
    velocidad = DISTANCIA_KM / (tiempo / 60)
    palomas[anilla]["velocidad"] = velocidad
    print("Tiempo registrado. Velocidad:", round(velocidad, 2), "km/h")

def mostrar_palomas():
    if len(palomas) == 0:
        print("No hay palomas registradas.")
    else:
        for anilla, datos in palomas.items():
            print(anilla, "|", datos["nombre"], "|", datos["propietario"])

def consultar_por_anilla():
    anilla = input("\nBuscar anilla (vacío para salir): ")
    if anilla == "":
        return
    if anilla in palomas:
        p = palomas[anilla]
        print("\nNombre:", p["nombre"])
        print("Propietario:", p["propietario"])
        if p["tiempo"] == None:
            print("Tiempo no registrado.")
        else:
            print("Tiempo:", p["tiempo"], "min")
            print("Velocidad:", round(p["velocidad"], 2), "km/h")
    else:
        print("No existe una paloma con esa anilla.")

def top_velocidad():
    lista_vel = []
    for anilla, datos in palomas.items():
        if datos["velocidad"] != None:
            lista_vel.append([anilla, datos["velocidad"]])
    if len(lista_vel) == 0:
        print("No hay velocidades registradas.")
        return
    lista_ordenada = sorted(lista_vel, key=lambda x: x[1], reverse=True)
    i = 0
    while i < len(lista_ordenada):
        print(i+1, ")", lista_ordenada[i][0], "-", round(lista_ordenada[i][1], 2), "km/h")
        i = i + 1