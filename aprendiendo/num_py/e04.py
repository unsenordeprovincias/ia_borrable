import numpy as np
# Crear una matriz de numpy de notas de 5 alumnos en 3 asignaturas sobre base 100
notas = np.array([[8.5, 9.0, 7.8],
                    [6.5, 7.0, 8.0],
                    [9.5, 8.5, 9.0],
                    [5.0, 6.0, 5.5],
                    [7.5, 8.0, 7.0]]) 
notas_medias = np.mean(notas, axis=1)
print(f"Notas de los alumnos:\n{notas}")
print(f"Notas medias de los alumnos: {notas_medias}")