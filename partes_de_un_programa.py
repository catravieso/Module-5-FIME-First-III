# Ejemplo:
numero_transaccion = 12345  # Número entero que representa el identificador de una transacción
precio_accion = 150.75  # Número decimal que representa el precio de una acción
volumen_negociado = 1000  # Número entero que representa el volumen de acciones negociadas
nombre_empresa = "Santander"  # Cadena de texto que representa el nombre de la empresa
es_rentable = True  # Booleano que indica si la inversión es rentable
precios_historicos = [145.50, 150.00, 148.75, 152.30]  # Lista de precios históricos de la acción

# Ejemplo:
precio_total = precio_accion * volumen_negociado  # Operador aritmético para calcular el precio total
es_caro = precio_accion > 200  # Operador de comparación para evaluar si el precio es mayor a 200
es_inversion_segura = es_rentable and not es_caro  # Operadores lógicos para evaluar condiciones complejas
codigo_transaccion = "TX" + str(numero_transaccion)  # Concatenación de cadenas para crear un código de transacción

# Ejemplo:
if es_rentable:
    print(f"La inversión en {nombre_empresa} es rentable.")
else:
    print(f"La inversión en {nombre_empresa} no es rentable.")

for i in range(5):
    print(f"Día {i + 1}: Precio de la acción: {precio_accion + i}")

while precio_accion < 200:
    precio_accion += 10
    print(f"Nuevo precio de la acción: {precio_accion}")