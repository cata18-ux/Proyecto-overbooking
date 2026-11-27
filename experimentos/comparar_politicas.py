import sys
import random
sys.path.append("src")
from mdp import *
from dp import programacion_dinamica
from montecarlo import monte_carlo, accion_greedy

random.seed(1)
valor_dp, politica_dp = programacion_dinamica()
Q, historial = monte_carlo(200000, 10000, mostrar=False)

def tiene_datos(estado):
    return (estado, ACEPTAR) in Q or (estado, RECHAZAR) in Q

visitas = {}
for t in range(5000):
    estado = estado_inicial()
    terminado = False
    while not terminado:
        if estado[3] != NINGUNA:
            visitas[estado] = visitas.get(estado, 0) + 1
        estado, recompensa, terminado = paso(estado, politica_dp[estado])

total = 0
coinciden = 0
sin_datos = 0
for estado, veces in visitas.items():
    total += veces
    if not tiene_datos(estado):
        sin_datos += veces
    elif accion_greedy(Q, estado) == politica_dp[estado]:
        coinciden += veces

print("Estados distintos visitados por la politica optima: ", len(visitas))
print("Decisiones donde DP y Monte Carlo coinciden: ", round(100 * coinciden / total, 1), "%")
print("Decisiones en estados sin datos de Monte Carlo: ", round(100 * sin_datos / total, 1), "%")

def letras_dp(dia, solicitud):
    texto = ""
    for n_bajas in range(MAX_RESERVAS + 1):
        accion = politica_dp[(dia, n_bajas, 0, solicitud)]
        texto += "A" if accion == ACEPTAR else "R"
    return texto 

def letras_mc(dia, solicitud):
    texto = ""
    for n_bajas in range(MAX_RESERVAS + 1):
        estado = (dia, n_bajas, 0, solicitud)
        if not tiene_datos(estado):
            texto += "?"
        elif accion_greedy(Q, estado) == ACEPTAR:
            texto += "A"
        else:
            texto += "R"
    return texto

for solicitud, nombre in [(BAJA, "BAJA"), (ALTA, "ALTA")]:
    print("\n Solicitud", nombre, "- columnas = n_bajas de 0 a", MAX_RESERVAS)
    for dia in [0, 10, 20, 29]:
        print("dia", dia, " DP:", letras_dp(dia, solicitud))
        print("MC: ", letras_mc(dia, solicitud))

def valor_de_accion(estado, accion):
    dia, n_bajas, n_altas, solicitud = estado
    bajas, altas = reservas_al_decidir(n_bajas, n_altas, solicitud, accion)
    total = 0
    for prob, b, a in distribucion_cancelaciones(bajas, altas):
        total += prob * valor_dp[dia + 1][(b, a)]
    return total

perdida_total = 0
decisiones_distintas = 0
decisiones_total = 0
perdida_maxima = 0
for estado, veces in visitas.items():
    if not tiene_datos(estado):
        continue
    decisiones_total += veces
    accion_mc = accion_greedy(Q, estado)
    if accion_mc != politica_dp[estado]:
        perdida = valor_de_accion(estado, politica_dp[estado]) - valor_de_accion(estado, accion_mc)
        perdida_total += veces * perdida
        decisiones_distintas += veces
        if perdida > perdida_maxima:
            perdida_maxima = perdida

print("\n Perdida promedio en las decisiones distintas: ", round(perdida_total / decisiones_distintas, 2))
print("Perdida promedio poor decision: ", round(perdida_total / decisiones_total, 3))
print("Mayor perdida de una decision: ", round(perdida_maxima, 2))

diferencias = []
for estado, veces in visitas.items():
    if not tiene_datos(estado):
        continue
    accion_mc = accion_greedy(Q, estado)
    if accion_mc != politica_dp[estado]:
        perdida = valor_de_accion(estado, politica_dp[estado]) - valor_de_accion(estado, accion_mc)
        diferencias.append((perdida, veces, estado))

diferencias.sort(reverse=True)
print("\nLas 5 decisiones con mayor perdida")
print("(perdida, veces visitada por DP, estado = (dia, n_bajas, n_altas, solicitud))")
for perdida, veces, estado in diferencias[:5]:
    print(round(perdida, 1), veces, estado)


