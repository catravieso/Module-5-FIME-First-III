# Ejemplo de algoritmo no determinista: Simulación de Monte Carlo para estimar el valor de una acción.
import random
from matplotlib import pyplot as plt
def simular_valor_accion(precio_inicial, deriva, volatilidad, tiempo):
    """
    Simula el valor de una acción usando el método de Monte Carlo.
    
    :param precio_inicial: Precio inicial de la acción.
    :param deriva: Deriva esperada del precio de la acción.
    :param volatilidad: Volatilidad del precio de la acción.
    :param tiempo: Tiempo en años.
    :return: Valor simulado de la acción al final del periodo, así como los valores intermedios.
    """
    valor_final = precio_inicial
    valores_intermedios = [valor_final]
    for _ in range(tiempo): # Simulamos por cada año
        cambio = (random.gauss(deriva, volatilidad)) * valor_final
        valor_final += cambio
        valores_intermedios.append(valor_final) 
    return valor_final, valores_intermedios

        

# Ejemplo de uso y visualización
precio_inicial = 100  # Precio inicial de la acción
deriva = 0.05  # Deriva esperada del precio de la acción
volatilidad = 0.03  # Volatilidad con respecto a la deriva
tiempo = 10  # Tiempo en años
num_simulaciones = 20 # Número de simulaciones a realizar

valores_finales = []
for _ in range(num_simulaciones):
    valor_final, valores_intermedios = simular_valor_accion(precio_inicial, deriva, volatilidad, tiempo)
    plt.plot(range(tiempo + 1), valores_intermedios, alpha=0.5)
    valores_finales.append(valor_final)
    print(f"Simulación: {valores_intermedios}")
plt.title('Simulación de Monte Carlo del valor de una acción')
plt.xlabel('Años')  
plt.ylabel('Valor de la acción')
plt.grid()
plt.savefig('simulacion_montecarlo.png')
print(f"Valores finales de la acción tras {tiempo} años: {valores_finales}")

# Truco para instalar matplotlib si no está instalado:
# 1. Abre una terminal.
# 2. Escribe `pip install matplotlib` y presiona Enter.