"""
Cálculo paso a paso en la posición de estudio theta2 = 35° (sección 4 del informe).

Uso:  python estudio_dinamico.py
"""
import numpy as np

from datos_dinamica import G, I_O2, MB3, J, K, R_M
from dinamica import newton_euler, par_lagrange
from parametros import THETA2_ESTUDIO, T   # Avance 3
from cinematica import tiempo_para          # Avance 3


def calcular():
    return newton_euler(tiempo_para(THETA2_ESTUDIO, 0.0, T / 2))


def imprimir(d):
    th = d["theta2"]
    print("=" * 64)
    print(f"POSICIÓN DE ESTUDIO  theta2 = {np.rad2deg(th):.1f}°  (t = {d['t']:.3f} s)")
    print("=" * 64)
    print(f"omega2 = {d['omega2']:.3f} rad/s, alpha2 = {d['alpha2']:.3f} rad/s²")
    print(f"a_A = ({d['a_A'][0]:.3f}, {d['a_A'][1]:.3f}) m/s², a_G2 = ({d['a_G2'][0]:.3f}, {d['a_G2'][1]:.3f}) m/s²")
    print("\n-- Constantes --")
    print(f"I_O2 = m2 L²/3 = {I_O2 * 1e3:.3f}e-3 kg m²")
    print(f"J = I_O2 + m3 L² = {J * 1e3:.2f}e-3 kg m²")
    print(f"K = (m2/2 + m3) L g = {K:.3f} N m")
    print("\n-- Lagrange --")
    print(f"T2 = J alpha2 + K cos th2 = {J * d['alpha2']:.4f} + {K * np.cos(th):.4f} "
          f"= {par_lagrange(th, d['alpha2']):.3f} N m")
    print("\n-- Newton-Euler --")
    print(f"F_A  = m3 (a_A + g j) = ({d['F_A'][0]:.3f}, {d['F_A'][1]:.3f}) N, |F_A| = {np.linalg.norm(d['F_A']):.3f} N")
    print(f"F_O2 = m2 (a_G2 + g j) + F_A = ({d['F_O2'][0]:.3f}, {d['F_O2'][1]:.3f}) N, "
          f"|F_O2| = {np.linalg.norm(d['F_O2']):.3f} N")
    print(f"T_sup - T_inf = (sum m b)(g + a_Ay)/r = ({MB3:.3f})({G + d['a_A'][1]:.3f})/{R_M:.3f} "
          f"= {d['dT']:.2f} N")
    print(f"T2 (Newton-Euler) = {d['T2']:.3f} N m,  potencia = {d['P']:.3f} W")


if __name__ == "__main__":
    imprimir(calcular())
