import numpy as np

# 1. Datos de 10 pacientes (10 filas) y 3 constantes (3 columnas)
# Generamos datos aleatorios para el ejemplo
np.random.seed(42) # Para que sea reproducible
datos_pacientes = np.random.uniform(low=60, high=120, size=(10, 3))

# 2. Definimos las medias ideales (un vector de 3 elementos)
# [Sistólica_media, FC_media, Temp_media]
medias_ideales = np.array([110, 75, 36.5])

# 3. Broadcasting en acción
# Restamos un array de (3,) a uno de (10, 3)
desviaciones = datos_pacientes - medias_ideales

print(f"Forma de datos: {datos_pacientes.shape}, {datos_pacientes}")
print(f"Forma de medias: {medias_ideales.shape}, {medias_ideales}")
print(f"Forma de desviaciones: {desviaciones.shape}, {desviaciones}")