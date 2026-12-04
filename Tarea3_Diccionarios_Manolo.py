# ESCENARIO 3: Mapa de registros TUF-2000M
# Estructura y correccion del codigo

# 1 Diccionario anidado de registros.

modbus_tuf = {
    "0x0001": {
        "nombre_registro": "Caudal instantaneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "REAL4"
    },
    "0x0005": {
        "nombre_registro": "Velocidad del fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "REAL4"
    },
    "0x0009": {
        "nombre_registro": "Totalizador positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "LONG"
    }
}
# 2 Funcion para mostrar el mapa completo
def mostrar_mapa():
    print("\n" + "=" * 80)
    print("                    MAPA DE REGISTROS MODBUS - TUF-2000M")
    print("=" * 80)
    print(
        f"{'Direccion':<14}"
        f"{'Nombre del registro':<27}"
        f"{'Unidad':<12}"
        f"{'Multiplicador':<17}"
        f"{'Formato':<12}"
    )
    print("-" * 80)
    for direccion, datos in modbus_tuf.items():
        print(
            f"{direccion:<14}"
            f"{datos['nombre_registro']:<27}"
            f"{datos['unit']:<12}"
            f"{datos['multiplier']:<17}"
            f"{datos['modbus_type']:<12}"
        )
    print("=" * 80)

# 3 Funcion para buscar un registro de forma segura
def consultar_registro(consulta):
    consulta = consulta.strip().lower()

    # Permitir direcciones como 1, 0001 o 0x0001
    if consulta.startswith("0x"):
        consulta = consulta[2:]
    consulta = consulta.upper()

    if consulta.isdigit():
        direccion = f"0x{int(consulta, 16):04X}"
        datos = modbus_tuf.get(direccion)

        if datos is not None:
            mostrar_detalle(direccion, datos)
            return True

    # Si no es una direccion, buscar por nombre
    for direccion, datos in modbus_tuf.items():
        if consulta.lower() == datos["nombre_registro"].lower():
            mostrar_detalle(direccion, datos)
            return True

    print("\nERROR DE DIRECCION: registro no encontrado.")
    print("Verifique la direccion o el nombre del registro.")
    return False

# 4 Funcion para mostrar el resultado de la consulta
def mostrar_detalle(direccion, datos):
    print("\n--- REGISTRO ENCONTRADO ---")
    print(f"Direccion:           {direccion}")
    print(f"Nombre del registro: {datos['nombre_registro']}")
    print(f"Unidad:              {datos['unit']}")
    print(f"Multiplicador:       {datos['multiplier']}")
    print(f"Formato de datos:    {datos['modbus_type']}")
    print("-" * 35)

# 5 Programa principal con control numerico de busquedas
def iniciar_programa():
    mostrar_mapa()
    max_intentos = 5
    intentos = 0

    print("\nPuede buscar por direccion o por nombre.")
    print("Ejemplos: 0x0001, 0x0005 o Caudal instantaneo.")
    print("Escriba SALIR para terminar.")

    while intentos < max_intentos:
        consulta = input(
            f"\nConsulta {intentos + 1} de {max_intentos}: "
        ).strip()

        if consulta.lower() == "salir":
            print("Programa finalizado.")
            break

        if consulta == "":
            print("Error: no ingreso ninguna direccion o nombre.")
            intentos += 1
            continue
        intentos += 1
        consultar_registro(consulta)
    else:
        print("\nSe alcanzo el limite de busquedas.")
        print("Programa finalizado.")

# 6 Ejecutar el programa
if __name__ == "__main__":
    iniciar_programa()
