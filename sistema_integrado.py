"""Sistema Integrado de Monitoreo y Control de Red de Gas Natural.

Integra el control de dosificación de presión (Transductor XMLP010BC71F)
y la consulta de registros Modbus del medidor ultrasónico TUF-2000M,
cumpliendo con el estándar internacional PEP 8.
"""

MODBUS_TUF = {
    "0x0001": {
        "nombre_registro": "Caudal instantaneo",
        "unidad": "m3/h",
        "multiplicador": 0.1,
        "tipo_modbus": "REAL4",
    },
    "0x0005": {
        "nombre_registro": "Velocidad del fluido",
        "unidad": "m/s",
        "multiplicador": 0.01,
        "tipo_modbus": "REAL4",
    },
    "0x0009": {
        "nombre_registro": "Totalizador positivo",
        "unidad": "m3",
        "multiplicador": 1.0,
        "tipo_modbus": "LONG",
    },
}

def mostrar_mapa_modbus():
    """Muestra en consola el mapa completo de registros TUF-2000M."""
    print("\n" + "=" * 79)
    print("              MAPA DE REGISTROS MODBUS - TUF-2000M")
    print("=" * 79)
    print(
        f"{'Direccion':<13}"
        f"{'Nombre del registro':<26}"
        f"{'Unidad':<11}"
        f"{'Multiplicador':<16}"
        f"{'Formato':<11}"
    )
    print("-" * 79)
    for direccion, datos in MODBUS_TUF.items():
        print(
            f"{direccion:<13}"
            f"{datos['nombre_registro']:<26}"
            f"{datos['unidad']:<11}"
            f"{datos['multiplicador']:<16}"
            f"{datos['tipo_modbus']:<11}"
        )
    print("=" * 79)

def mostrar_detalle_registro(direccion, datos):
    """Imprime el detalle técnico de un registro Modbus específico."""
    print("\n--- REGISTRO ENCONTRADO ---")
    print(f"Direccion:           {direccion}")
    print(f"Nombre del registro: {datos['nombre_registro']}")
    print(f"Unidad:              {datos['unidad']}")
    print(f"Multiplicador:       {datos['multiplicador']}")
    print(f"Formato de datos:    {datos['tipo_modbus']}")
    print("-" * 35)


def consultar_registro(consulta):
    """Busca un registro Modbus por dirección hexadecimal o nombre."""
    consulta_limpia = consulta.strip().lower()

    if consulta_limpia.startswith("0x"):
        consulta_limpia = consulta_limpia[2:]
    consulta_upper = consulta_limpia.upper()

    if consulta_upper.isdigit():
        direccion = f"0x{int(consulta_upper, 16):04X}"
        datos = MODBUS_TUF.get(direccion)
        if datos is not None:
            mostrar_detalle_registro(direccion, datos)
            return True

    for direccion, datos in MODBUS_TUF.items():
        if consulta_limpia == datos["nombre_registro"].lower():
            mostrar_detalle_registro(direccion, datos)
            return True

    print("\nERROR DE DIRECCION: registro no encontrado.")
    print("Verifique la direccion o el nombre del registro.")
    return False


def ejecutar_control_presion(presion_inicial=1.0, total_lecturas=10):
    """Simula la dosificación y control de presión en la red de gas."""
    presion = presion_inicial
    sistema_activo = True

    print("\n" + "=" * 79)
    print("     CONTROL DE PRESIÓN EN RED DE GAS (XMLP010BC71F)")
    print("=" * 79)

    for lectura in range(total_lecturas):
        print(f"Lectura {lectura + 1}: {presion:.1f} Bar")

        if presion >= 6.0:
            print("CRITICO: Ruptura inminente. Abortar operacion.")
            sistema_activo = False
            break

        if presion < 2.0:
            print("Accion: Inyectando presion de gas a la red.")
            presion += 1.0
        elif 2.0 <= presion <= 4.5:
            print("Accion: Flujo nominal estabilizado.")
            presion += 0.5
        elif presion > 4.5:
            print("ALERTA: Purga de emergencia abierta (abrir_escape).")
            presion -= 1.5

    if sistema_activo:
        print(
            f"\nSimulacion terminada por numero de lecturas "
            f"({total_lecturas})."
        )


def gestionar_consultas_modbus():
    """Gestiona el ciclo interactivo de búsqueda de registros Modbus."""
    mostrar_mapa_modbus()
    max_intentos = 5
    intentos = 0

    print("\nPuede buscar por direccion o por nombre.")
    print("Ejemplos: 0x0001, 0x0005 o Caudal instantaneo.")
    print("Escriba SALIR para volver al menu.")

    while intentos < max_intentos:
        consulta = input(
            f"\nConsulta {intentos + 1} de {max_intentos}: "
        ).strip()

        if consulta.lower() == "salir":
            print("Consulta de registros finalizada.")
            break

        if consulta == "":
            print("Error: no ingreso ninguna direccion o nombre.")
            intentos += 1
            continue

        intentos += 1
        consultar_registro(consulta)
    else:
        print("\nSe alcanzo el limite de busquedas permitidas.")


def iniciar_sistema():
    """Menú principal del sistema integrado de ingeniería."""
    while True:
        print("\n" + "=" * 79)
        print("  SISTEMA INTEGRADO DE AUTOMATIZACIÓN - RED DE GAS NATURAL")
        print("=" * 79)
        print("1. Ejecutar control de presion (Tarea 2 - XMLP010BC71F)")
        print("2. Consultar registros Modbus (Tarea 3 - TUF-2000M)")
        print("3. Ejecutar secuencia completa integrada")
        print("4. Salir del sistema")

        opcion = input("\nSeleccione una opcion (1-4): ").strip()

        if opcion == "1":
            ejecutar_control_presion()
        elif opcion == "2":
            gestionar_consultas_modbus()
        elif opcion == "3":
            ejecutar_control_presion()
            gestionar_consultas_modbus()
        elif opcion == "4":
            print("Sistema finalizado correctamente.")
            break
        else:
            print("Opcion no valida. Intente nuevamente.")

if __name__ == "__main__":
    iniciar_sistema()
