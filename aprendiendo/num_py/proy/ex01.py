# Incrementar el brillo de una radiografía
import numpy as np
from PIL import Image

# Cargar la imagen en escala de grises
image = Image.open("aprendiendo/num_py/proy/assets/radiografia.jpg").convert("L")
image_array = np.array(image).astype(np.uint16)

print(f"Forma original de la imagen: {image_array.shape}")

# Incrementar el brillo multiplicando sumando 100 y luego recortando por arriba. Quema la imagen
increment_brightness = 100
incremented_array = image_array + increment_brightness
corrected_array = np.where(incremented_array > 255, 255, incremented_array).astype(np.uint8)
corrected_array = corrected_array.astype(np.uint8)
print(corrected_array.dtype)

new_image = Image.fromarray(corrected_array)
new_image.save("aprendiendo/num_py/proy/assets/radiografia_brightened.jpg")

# aplicar minmax normalization a incremented_array
min_val = 0
max_val = 155
normalized_array = (incremented_array - min_val) * (255 / (max_val - min_val))
normalized_array = normalized_array.astype(np.uint8)
normalized_image = Image.fromarray(normalized_array)
normalized_image.save("aprendiendo/num_py/proy/assets/radiografia_normalized.jpg")