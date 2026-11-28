import numpy as np
import matplotlib.pyplot as plt

# 1. Leer el archivo CSV
equipos = np.loadtxt("equiposChampions.csv", delimiter=",",
                     skiprows=1, usecols=0, dtype=str)

datos = np.loadtxt("equiposChampions.csv", delimiter=",",
                   skiprows=1, usecols=(2, 3, 4, 5, 6), dtype=int)

# 2. Calcular los puntos de cada equipo
puntos = datos[:, 0] * 3 + datos[:, 1]

# 3. Calcular la diferencia de goles
diferencia = datos[:, 3] - datos[:, 4]

# 4. Guardar los resultados en un nuevo archivo CSV
resultados = np.column_stack((equipos, puntos, diferencia))

np.savetxt("tabla_posiciones.csv", resultados, delimiter=",",
           fmt="%s", header="Equipo,Puntos,Diferencia de goles",
           comments="")

# 5. Crear la gráfica de barras
plt.figure(figsize=(14, 6))
plt.bar(equipos, puntos)
plt.title("Puntos obtenidos por los equipos de la Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntos")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("grafica_champions.png", dpi=300)
plt.show()