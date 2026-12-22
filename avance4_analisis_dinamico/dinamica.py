"""
Análisis dinámico del brazo con gripper paralelo al suelo (Avance 4).

Dos métodos del curso:

1. Lagrange (ec. 1-4 del informe): una coordenada generalizada, theta2.
       T = 1/2 I_O2 w2^2 + 1/2 m3 v_A^2,   V = m2 g (L/2) sen th2 + m3 g L sen th2
       ->  T2 = J alpha2 + K cos th2

2. Newton-Euler (ec. 5-9): diagramas de cuerpo libre del gripper (eslabón 3)
   y del brazo (eslabón 2). Da el mismo par T2 y además las reacciones en los
   ejes A y O2 y la fuerza que transmite la correa.

Las aceleraciones vienen del análisis cinemático del Avance 3.
Unidades: N, N m, m, s.
"""
import numpy as np

from datos_dinamica import (G, R_M, M2, I_O2, M3, MB3, J, K)
from cinematica import estado   # Avance 3

J_HAT = np.array([0.0, 1.0])


def cruz_z(r, f):
    """Componente z de r x f en el plano."""
    return r[0] * f[1] - r[1] * f[0]


def par_lagrange(theta2, alpha2):
    """Par del motor con la ecuación de Lagrange (ec. 4)."""
    return J * alpha2 + K * np.cos(theta2)


def newton_euler(t):
    """Fuerzas y par del motor en el instante t de la maniobra."""
    s = estado(t)
    th2, w2, a2 = s["theta2"], s["omega2"], s["alpha2"]
    r_A = s["r_A"] / 1000.0      # m
    r_G2 = s["r_G2"] / 1000.0
    a_A, a_G2 = s["a_A"], s["a_G2"]

    # Eslabón 3 (traslación, alpha3 = 0)
    #   Suma de fuerzas (ec. 5):  F_A + F_correa - m3 g j = m3 a_A
    #   La pretensión de la correa actúa a lo largo del brazo; aquí se separa
    #   y F_A es la parte debida al peso y a la inercia.
    F_A = M3 * (a_A + G * J_HAT)
    #   Suma de momentos en A (ec. 6): r (T_sup - T_inf) = sum m_i b_i (g + a_Ay)
    dT = MB3 * (G + a_A[1]) / R_M

    # Eslabón 2 (rotación alrededor de O2)
    #   Suma de fuerzas (ec. 7): F_O2 - F_A - m2 g j = m2 a_G2
    F_O2 = M2 * (a_G2 + G * J_HAT) + F_A
    #   Suma de momentos en O2 (ec. 8): T2 - r_A x F_A - r_G2 x m2 g j = I_O2 alpha2
    T2 = I_O2 * a2 + cruz_z(r_A, F_A) + cruz_z(r_G2, M2 * G * J_HAT)

    return dict(t=t, theta2=th2, omega2=w2, alpha2=a2, a_A=a_A, a_G2=a_G2,
                F_A=F_A, F_O2=F_O2, dT=dT, T2=T2, P=T2 * w2,
                T2_inercia=J * a2, T2_gravedad=K * np.cos(th2))
