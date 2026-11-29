#Escenario 1: Sensor de Calidad de Aire Industrial (BME680 – Protocolo I2C).
mapa_bme680 = {
    "0x60": {
        "status": False,
        "calib_val": 14,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

MAX_CONSULTAS = 5
contador = 0

print("CONSULTA DE REGISTROS DEL SENSOR BME680")
print("Ingrese una direccion hexadecimal o un nombre de campo.")
print("Escriba SALIR para terminar.")

while contador < MAX_CONSULTAS:
    consulta = input("\nIngrese la consulta: ").strip()

    if consulta.upper() == "SALIR":
        print("Programa finalizado.")
        break

    registro = mapa_bme680.get(consulta.lower())

    if registro is not None:
        print("\nRegistro encontrado:")
        print("Direccion:", consulta.lower())

        for campo, valor in registro.items():
            print(f"{campo}: {valor}")

    else:
        encontrado = False

        for direccion, datos in mapa_bme680.items():
            if consulta.lower() in datos:
                print("\nDato encontrado:")
                print("Direccion:", direccion)
                print(
                    f"{consulta.lower()}: "
                    f"{datos.get(consulta.lower())}"
                )
                encontrado = True
                break

        if not encontrado:
            print(
                "Consulta no valida: registro o campo "
                "no encontrado."
            )

    contador += 1

print("\nConsultas realizadas:", contador)

if contador >= MAX_CONSULTAS:
    print("Se alcanzo el limite maximo de consultas.")
