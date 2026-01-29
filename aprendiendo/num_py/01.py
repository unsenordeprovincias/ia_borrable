import numpy as np

np_temperaturas = np.array([32, 45.5, 28, 39, 50])
ls_temperaturas = [32, 45.5, 28, 39, 50]

print(np_temperaturas.dtype)
print(np_temperaturas.shape)
print(np_temperaturas.strides)

np_fahrenheit = (np_temperaturas * 9/5) + 32
ls_fahrenheit = [(temp * 9/5) + 32 for temp in ls_temperaturas]
