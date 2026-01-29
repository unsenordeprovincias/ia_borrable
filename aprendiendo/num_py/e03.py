import numpy as np

velocidades = np.array([120, 150, 90, 200, 110])  # 
elevadas = velocidades > 140
velocidades_corregidas = velocidades.copy()
velocidades_corregidas[elevadas] = 140
vc1 = np.where(velocidades > 140, 140, velocidades)
print(f"Velocidades originales: {velocidades}")
print(f"Velocidades elevadas (>140 km/h): {velocidades[elevadas]}")
print(f"Velocidades corregidas: {velocidades_corregidas}")
print(f"Velocidades corregidas (np.where): {vc1}")