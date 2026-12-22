"""
Verificaciones del análisis dinámico.

1. Lagrange vs Newton-Euler: los dos métodos deben dar el mismo par T2.
2. Trabajo y energía: el trabajo del motor hasta cada instante debe ser igual
   al cambio de energía cinética más potencial, E = 1/2 J w2^2 + K sen th2.

Uso:  python verificacion_dinamica.py
"""
import numpy as np

from datos_dinamica import J, K
from dinamica import newton_euler, par_lagrange
from parametros import T   # Avance 3


def ejecutar(n=6001):
    tt = np.linspace(0, T, n)
    ds = [newton_euler(t) for t in tt]
    T_ne = np.array([d["T2"] for d in ds])
    T_lg = np.array([par_lagrange(d["theta2"], d["alpha2"]) for d in ds])
    err_par = np.max(np.abs(T_ne - T_lg))

    P = np.array([d["P"] for d in ds])
    W = np.concatenate([[0.0], np.cumsum((P[1:] + P[:-1]) / 2 * np.diff(tt))])   # trapecios
    E = np.array([0.5 * J * d["omega2"]**2 + K * np.sin(d["theta2"]) for d in ds])
    err_energia = np.max(np.abs(W - (E - E[0])))

    print("=" * 64)
    print("VERIFICACIONES")
    print("=" * 64)
    print(f"1. |T2(Newton-Euler) - T2(Lagrange)| máx = {err_par:.1e} N m")
    print(f"2. |trabajo del motor - cambio de energía| máx = {err_energia:.1e} J "
          f"(trabajo total = {W[-1]:.1e} J)")
    return dict(err_par=err_par, err_energia=err_energia, trabajo_total=W[-1])


if __name__ == "__main__":
    ejecutar()
