
# Datos simulados del sensor RTD PT100
temperaturas_caldera = [
    110.5, 112.3, 115.8, 111.2, 118.4
] * 2000


def filtrar_ruido_termico_optimizado():
    suma_acumulada = 0.0
    temperaturas_filtradas = []

    for indice, temperatura in enumerate(
        temperaturas_caldera, start=1
    ):
        suma_acumulada += temperatura
        promedio = suma_acumulada / indice
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


# Procesamiento de las lecturas
resultado = filtrar_ruido_termico_optimizado()

# Resultado final
promedio_final = resultado[-1]

print("VALIDACIÓN DEL SENSOR RTD PT100")

if all(-200 <= t <= 850 for t in temperaturas_caldera):
    print("Sensor PT100: lecturas dentro del rango de medición.")
else:
    print("ALERTA: lectura fuera del rango del sensor PT100.")

if promedio_final >= 115:
    print("ALERTA: temperatura promedio elevada.")
else:
    print("Estado: temperatura promedio dentro del límite establecido.")

print(f"Cantidad de lecturas: {len(temperaturas_caldera)}")
print(f"Temperatura promedio: {promedio_final:.2f} °C")
