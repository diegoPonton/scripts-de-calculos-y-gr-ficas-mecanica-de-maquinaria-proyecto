"""
Datos de masa del mecanismo para el análisis dinámico (Avance 4).

La geometría y la maniobra se toman del Avance 3 (avance3_analisis_cinematico/
parametros.py). Las masas son estimaciones para piezas impresas en PLA y
cumplen el límite de 300 g del conjunto móvil sin carga (Avance 1). Si se
tienen las masas del modelo de Inventor, basta con cambiarlas aquí y volver a
ejecutar main.py.
"""
import os
import sys

# Reutiliza la geometría y la cinemática del Avance 3
AVANCE3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "avance3_analisis_cinematico")
sys.path.append(os.path.abspath(AVANCE3))

from parametros import L, R_TRASERA  # noqa: E402  (mm)

G = 9.81                      # gravedad [m/s^2]
L_M = L / 1000.0              # longitud del brazo [m]
R_M = R_TRASERA / 1000.0      # radio de las poleas [m]

# --- Eslabón 2: brazo (dos barras de PLA y cuatro rodamientos 608) ---------
M2 = 0.100                    # masa [kg]
I_G2 = M2 * L_M**2 / 12       # barra uniforme respecto de su centro [kg m^2]
I_O2 = I_G2 + M2 * (L_M / 2)**2   # Steiner: respecto del eje O2 = m L^2 / 3

# --- Eslabón 3: polea delantera + gripper + carga (se traslada) ------------
M_GRIPPER = 0.150             # polea, eje, placa, actuador y dedos [kg]
B_GRIPPER = 0.060             # su centro de masa, delante de A [m]
M_CARGA = 0.200               # carga útil mínima del Avance 1 [kg]
B_CARGA = 0.125               # centro de la carga, entre los dedos [m]
M3 = M_GRIPPER + M_CARGA      # masa total del eslabón 3 [kg]
MB3 = M_GRIPPER * B_GRIPPER + M_CARGA * B_CARGA   # primer momento [kg m]

# La correa se considera sin masa, y se desprecia la fricción en los rodamientos.

# Constantes de la ecuación de movimiento (Lagrange):
#   T2 = J * alpha2 + K * cos(theta2)
J = I_O2 + M3 * L_M**2                 # inercia equivalente respecto de O2
K = (M2 * L_M / 2 + M3 * L_M) * G      # par de gravedad con el brazo horizontal
