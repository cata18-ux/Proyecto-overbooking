# Optimización de reservas de hotel con overbooking mediante aprendizaje reforzado

## Descripción

Un hotel recibe solicitudes de reserva para una noche determinada durante `T = 30` días de venta. Cada día puede llegar una solicitud de tarifa baja o alta, y el agente decide si aceptarla o rechazarla. Como algunas reservas se cancelan y algunos huéspedes no se presentan, al hotel le conviene aceptar más reservas que habitaciones (overbooking). Pero si llegan más huéspedes que habitaciones, debe pagar una compensación por cada uno sin habitación.

El objetivo es aprender una política que maximice el ingreso esperado. El problema se modela como un MDP finito y episódico, y se resuelve con dos métodos que luego se comparan:

- **Programación dinámica (DP):** solución exacta (inducción hacia atrás), usando las probabilidades del modelo.
- **Monte Carlo (MC):** el agente aprende solo jugando episodios simulados, sin conocer las probabilidades.

No se usa ninguna librería de aprendizaje reforzado.

## Modelo (MDP)

- **Estado:** `(dia, n_bajas, n_altas, solicitud)`: día actual, reservas aceptadas de tarifa baja y alta, y solicitud recibida (ninguna, baja o alta). Con 10 habitaciones y hasta 5 reservas de overbooking, hay unos 12.000 estados.
- **Acciones:** rechazar o aceptar la solicitud recibida.
- **Transición:** cada reserva se cancela con probabilidad `0.02` por día. Las probabilidades de llegada de cada tipo de solicitud dependen del día (las tarifas altas se vuelven más frecuentes cerca de la noche).
- **Recompensa:** al final del episodio, cada huésped se presenta con probabilidad `0.9`. Se asignan las habitaciones con prioridad a la tarifa alta. Recompensa = ingresos de las habitaciones ocupadas - costo de compensación por cada huésped sin habitación.

### Parámetros por defecto (en `src/mdp.py`)

| Parámetro | Valor |
|---|---|
| Días de venta | 30 |
| Habitaciones | 10 |
| Reservas extra permitidas (overbooking) | 5 |
| Precio tarifa baja / alta | 100 / 200 |
| Costo de compensación por huésped | 300 |
| Probabilidad de cancelar (por día) | 0.02 |
| Probabilidad de presentarse | 0.9 |


```

## Uso

Ejecutar los comandos desde la raíz del repositorio.

```bash
# Pruebas del modelo
pytest tests/

# Programación dinámica: valor óptimo y política (tarda unos segundos)
python src/dp.py

# Monte Carlo: curva de aprendizaje por consola (tarda unos minutos)
python src/montecarlo.py

# Comparación completa de recompensas y convergencia, con gráfico en resultados/ (varios minutos)
python experimentos/comparar.py

# Comparación de las políticas de DP y MC (varios minutos)
python experimentos/comparar_politicas.py
```

## Resultados principales

Con los parámetros por defecto:

- **DP** obtiene un valor esperado óptimo de **1160,33**.
- **Monte Carlo** (200.000 episodios, 3 semillas) alcanza **1129,16**, el **97,31 %** del óptimo.
- Las políticas de DP y MC coinciden en el **78,3 %** de las decisiones.

![Convergencia de Monte Carlo](resultados/convergencia.png)

El detalle del análisis está en el informe (`informe/Informe_proyecto.pdf`) y la presentación en `presentacion/Presentacion_proyecto.pdf`.


## Reproducibilidad

Los experimentos usan semillas fijas (`random.seed`), pero distintas versiones de Python pueden dar resultados ligeramente distintos.

