import numpy as np
# Crear un array de 100 temperaturas con decimales entre -10 y 60 grados Celsius

np_temperaturas = np.random.uniform(-10, 60, 10)
normalized_temperatures = np.where(np_temperaturas < 0, 0, np_temperaturas)
alarms = np.where(normalized_temperatures > 30, 1, 0)

# Imprimir resultados
print(f"Temperaturas originales: {np_temperaturas}")
print(f"Temperaturas normalizadas: {normalized_temperatures}")
print(f"Alarmas (1 si >30°C, 0 si ≤30°C): {alarms}")
