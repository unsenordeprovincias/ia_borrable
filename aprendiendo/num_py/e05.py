import numpy as np
# Crear un array de temperaturas en grados Celsius, rango de -10 a 60
np_temperaturas = np.array([32, 45.5, 28, 39, 50, -5, 0, 15, 22.5, 60, -10])
regular_temperaturas =(np_temperaturas >= 0) & (np_temperaturas < 40)
np_temperaturas_validas = np_temperaturas[regular_temperaturas]
print(f"Todas las temperaturas: {np_temperaturas}")
print(f"Temperaturas válidas (0-40 °C): {np_temperaturas_validas}")