from sentence_transformers import SentenceTransformer
import numpy as np

# 1. Cargamos un modelo (este usa 384 dimensiones, es más ligero que el de 1536 pero igual de ilustrativo)
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. Definimos nuestras "albóndigas" de texto
frases = [
    "Harry Potter es un niño mago que vive en un armario.", # A
    "Ender Wiggin es un niño genio reclutado para una guerra espacial.", # B
    "El análisis de tensores permite entender transformaciones lineales.", # C
]

# 3. Transformación: De texto a Tensores (Embeddings)
vectores = model.encode(frases)

def similitud(v1, v2):
    # Producto escalar / (norma v1 * norma v2)
    return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))

# 4. Comparamos
sim_A_B = similitud(vectores[0], vectores[1])
sim_A_C = similitud(vectores[0], vectores[2])

print(f"Dimensión del vector: {vectores[0].shape}")
print(f"Similitud Harry vs Ender (Niños elegidos): {sim_A_B:.4f}")
print(f"Similitud Harry vs Tensores (Sin relación): {sim_A_C:.4f}")