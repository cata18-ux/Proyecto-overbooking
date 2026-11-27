import sys
import random
from statistics import mean, stdev
sys.path.append("src")
import matplotlib.pyplot as plt
from mdp import *
from dp import programacion_dinamica
from montecarlo import monte_carlo, evaluar
import os
os.makedirs("resultados", exist_ok=True)

EPISODIOS = 200000
CADA = 10000
SEMILLAS = [1, 2, 3]

valor_dp, politica_dp = programacion_dinamica()
optimo = valor_dp[0][(0,0)]
print("Optimo DP: ", round(optimo, 2))

curvas = []
finales = []
for semilla in SEMILLAS:
    random.seed(semilla)
    Q, historial = monte_carlo(EPISODIOS, CADA, mostrar=False)
    curvas.append([promedio for t, promedio in historial])
    final = evaluar(Q, 20000)
    finales.append(final)
    print("semilla", semilla, "-> recompensa final:", round(final, 2))

print("\nMonte carlo final (promedio semillas): ", round(mean(finales), 2), "+-", round(stdev(finales), 2))
print("Porcentaje optimo: ", round(100 * mean(finales) / optimo, 2), "%")

#grafico de convergencia
episodios = [ep for ep, t in historial]
promedios = [mean(curva[i] for curva in curvas) for i in range(len(episodios))]

plt.plot(episodios, promedios, label="Monte carlo (promedio semillas)")
plt.axhline(optimo, color="red", linestyle="--", label="Optimo")
plt.xlabel("Episodios entrenamiento")
plt.ylabel("Recompensa promedio de la politica")
plt.title("Convergencia de Monte carlo hacia el optimo")
plt.legend()
plt.savefig("resultados/convergencia.png", dpi=150)
print("Grafico guardado en resultados")