import random
from mdp import *
from dp import programacion_dinamica

EPSILON = 0.1 #probabilidad explorar

def accion_greedy(Q, estado):
    q_rechazar = Q.get((estado, RECHAZAR), 0)
    q_aceptar = Q.get((estado, ACEPTAR), 0)
    if q_aceptar > q_rechazar:
        return ACEPTAR
    if q_rechazar > q_aceptar:
        return RECHAZAR
    return random.choice([RECHAZAR, ACEPTAR])

def elegir_accion(Q, estado):
    solicitud = estado[3]
    if solicitud == NINGUNA:
        return RECHAZAR
    if random.random() < EPSILON:
        return random.choice([RECHAZAR, ACEPTAR])
    return accion_greedy(Q, estado)

def generar_episodio(Q):
    estado = estado_inicial()
    visitados = []
    terminado = False
    while not terminado:
        accion = elegir_accion(Q, estado)
        if estado[3] != NINGUNA:
            visitados.append((estado, accion))
        estado, recompensa, terminado = paso(estado, accion)
    return visitados, recompensa #recompensa solo llega al final

def evaluar(Q, episodios):
    total = 0
    for t in range(episodios):
        estado = estado_inicial()
        terminado = False
        while not terminado:
            if estado[3] == NINGUNA:
                accion = RECHAZAR
            else:
                accion = accion_greedy(Q, estado)
            estado, recompensa, terminado = paso(estado, accion)
            total += recompensa
    return total / episodios

def monte_carlo(episodios, cada=10000, mostrar = True):
    Q = {}
    N = {}
    historial = []

    for ep in range(1, episodios + 1):
        visitados, G = generar_episodio(Q)
        for estado, accion in visitados:
            clave = (estado, accion)
            N[clave] = N.get(clave, 0) + 1
            Q[clave] = Q.get(clave, 0) + (G - Q.get(clave, 0)) / N[clave]

        if ep % cada == 0:
            promedio = evaluar(Q, 2000)
            historial.append((ep, promedio))
            if mostrar:
                print("episodios:", ep, " recompensa promedio:", round(promedio, 2))


    return Q, historial

if __name__ == "__main__":
    random.seed(0) #para que los resultados se puedan repetir

    valor_dp, politica_dp = programacion_dinamica()
    print("Valor optimo segun DP: ", round(valor_dp[0][(0,0)], 2), "\n")

    Q, historial = monte_carlo(200000)

    print("\nPolitica aprendida ante una solicitud baja")
    print("A = aceptar, R = rechazar, ? = estado sin datos")
    for dia in [0, 10, 20, 29]:
        letras = ""
        for n_bajas in range(MAX_RESERVAS + 1):
            estado = (dia, n_bajas, 0, BAJA)
            if (estado, ACEPTAR) not in Q and (estado, RECHAZAR) not in Q:
                letras += "?"
            elif accion_greedy(Q, estado) == ACEPTAR:
                letras += "A"
            else:
                letras += "R"
        print("dia", dia, ":", letras)