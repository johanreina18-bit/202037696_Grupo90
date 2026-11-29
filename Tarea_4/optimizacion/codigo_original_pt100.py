
# ESCENARIO 2: Codigo original

temperaturas_caldera = [
    110.5, 112.3, 115.8, 111.2, 118.4
] * 2000


def filtrar_ruido_termico():
    temperaturas_filtradas = []

    for i in range(len(temperaturas_caldera)):
        # Ineficiencia: reinicia la suma
        suma_temporal = 0

        # Ineficiencia: segundo ciclo anidado
        for j in range(0, i + 1):
            suma_temporal = (
                suma_temporal + temperaturas_caldera[j]
            )

        promedio = suma_temporal / (i + 1)
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas
# Procesamiento de las lecturas
resultado = filtrar_ruido_termico()

# Resultado final
promedio_final = resultado[-1]

print("VALIDACIÓN DEL SENSOR RTD PT100")
print("Cantidad de lecturas:", len(temperaturas_caldera))
print(f"Temperatura promedio: {promedio_final:.2f} °C")
# Medición del tiempo de ejecución
