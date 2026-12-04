# ESCENARIO 2: Dosificacion de presion en red de gas natural (Transductor XMLP010BC71F)
# Codigo refactorizado con identacion y orden logico segun datasheet

#definicion de variables
presion = 1.0            # presion en Bar
sistema_activo = True    # Bandera control bucle

#Bucle de Control
for lectura in range(10):
    print(f"lectura {lectura + 1}: {presion:} Bar")

    # Condicion critica Abortar
    if presion >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar operacion.")
        sistema_activo = False
        break
    # Presion insuficiente (inyectar_gas)
    if presion < 2.0:
        print("Acción: Inyectando presión de gas a la red.")
        presion +=1.0

    # Presion nominal (flujo_normal)
    elif presion >= 2.0 and presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.5
    # Purga de seguridad (abrir_escape)
    elif presion > 4.5:
            print ("⚠️  alerta.purga de emergncia abierta (abrir_escape)")
            presion -=1.5

# Mensaje fin de la simulacion
if range(10):
    print("lectura: simulacion terminada por numero de lecturas (10)") 
