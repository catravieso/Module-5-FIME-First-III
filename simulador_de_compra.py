# Simularemos un vector de precios.
# En un escenario real, estos valores podrían leerse de un archivo, de una base de datos, o directamente de una API de mercado.
precios = [70, 49, 48, 51, 43, 55, 49]

# Empezamos con 0 acciones
acciones_totales = 0

# Para manejar la salida de forma estructurada, crearemos listas
# que guarden la acción a realizar y el número de acciones
# tras la posible compra.
acciones_realizadas = []
acciones_acumuladas = []

# Recorremos cada precio y aplicamos la lógica:
for precio in precios:
    if precio < 50 and acciones_totales < 300:
        accion = "Comprar 100"
        acciones_totales += 100
        # acciones_totales = acciones_totales + 100
    else:
        accion = "Mantener"

    acciones_realizadas.append(accion)
    acciones_acumuladas.append(acciones_totales)

# Mostramos los resultados de forma tabular.
# De forma sencilla, imprimimos cada fila:
print("Día | Precio | Acción       | Acciones Totales")
print("-----------------------------------------------")
for i in range(len(precios)):
    print(f"{i+1:>3} | {precios[i]:>6} | {acciones_realizadas[i]:<12} | {acciones_acumuladas[i]:>16}")