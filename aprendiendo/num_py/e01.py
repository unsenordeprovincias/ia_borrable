import numpy as np

ventas_base = np.array([1500, 2300, 1800, 2000, 1700, 2500, 3000])
ventas = ventas_base * 1.21  # Aumentar ventas en un 20%
print(f"Total ventas semanales: {np.sum(ventas_base):.2f} € y con IVA: {np.sum(ventas):.2f} €")
print(f"Promedio de ventas diarias: {np.mean(ventas_base):.2f} € y con IVA: {np.mean(ventas):.2f} €")
