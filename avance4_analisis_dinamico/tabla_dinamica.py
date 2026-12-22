"""
Resultados dinámicos cada 30° de la maniobra (Tabla 2 del informe) y máximos.

Genera:
    resultados/tabla_dinamica.csv
    resultados/tabla_dinamica.tex   (filas para la tabla del informe)

Uso:  python tabla_dinamica.py
"""
import csv
import os

import numpy as np

from dinamica import newton_euler
from parametros import T          # Avance 3
from cinematica import tiempo_para  # Avance 3

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados")
COLUMNAS = ["theta2_deg", "t_s", "omega2_rad_s", "alpha2_rad_s2", "T2_Nm",
            "FA_N", "FO2_N", "dT_N"]
DECIMALES = [3, 3, 3, 3, 2, 2, 2]


def fila(d, deg):
    return [deg, d["t"], d["omega2"], d["alpha2"], d["T2"],
            np.linalg.norm(d["F_A"]), np.linalg.norm(d["F_O2"]), d["dT"]]


def filas(paso_deg=30):
    out = []
    for deg in range(-60, 241, paso_deg):
        t = 0.0 if deg == -60 else T if deg == 240 else tiempo_para(np.deg2rad(deg))
        out.append(fila(newton_euler(t), deg))
    return out


def maximos(n=6001):
    tt = np.linspace(0, T, n)
    ds = [newton_euler(t) for t in tt]
    T2 = np.array([d["T2"] for d in ds])
    P = np.array([d["P"] for d in ds])
    FA = np.array([np.linalg.norm(d["F_A"]) for d in ds])
    FO2 = np.array([np.linalg.norm(d["F_O2"]) for d in ds])
    dT = np.array([d["dT"] for d in ds])
    th = np.rad2deg([d["theta2"] for d in ds])
    i_pos, i_neg = int(np.argmax(T2)), int(np.argmin(T2))
    return dict(
        T2_max=T2[i_pos], th_T2_max=th[i_pos], t_T2_max=tt[i_pos],
        T2_min=T2[i_neg], th_T2_min=th[i_neg], t_T2_min=tt[i_neg],
        P_max=P.max(), P_min=P.min(),
        FA_max=FA.max(), FO2_max=FO2.max(), dT_max=dT.max(), dT_min=dT.min(),
    )


def _redondear(x, dec):
    """Redondeo simétrico: evita que 0.4905 y -0.4905 salgan distintos."""
    x = round(x + np.copysign(1e-9, x), dec)
    return 0.0 if x == 0 else x


def _limpio(x, dec):
    return f"{_redondear(x, dec):.{dec}f}"


def guardar(tabla):
    os.makedirs(CARPETA, exist_ok=True)
    with open(os.path.join(CARPETA, "tabla_dinamica.csv"), "w", newline="", encoding="utf8") as fh:
        w = csv.writer(fh)
        w.writerow(COLUMNAS)
        for f in tabla:
            w.writerow([f[0]] + [round(v, 4) + 0.0 for v in f[1:]])
    lineas = []
    for f in tabla:
        celdas = [str(f[0])] + [_limpio(v, d) for v, d in zip(f[1:], DECIMALES)]
        lineas.append(" & ".join(celdas).replace("-", "$-$") + r" \\")
    with open(os.path.join(CARPETA, "tabla_dinamica.tex"), "w", encoding="utf8") as fh:
        fh.write("\n".join(lineas) + "\n")


def imprimir(tabla, mx):
    print(f"{'th2[°]':>7} {'t[s]':>6} {'w2':>6} {'a2':>7} {'T2[Nm]':>7} {'|FA|':>6} {'|FO2|':>6} {'dT[N]':>6}")
    for f in tabla:
        f = [f[0]] + [_redondear(v, 3) for v in f[1:]]
        print(f"{f[0]:>7d} {f[1]:6.3f} {f[2]:6.3f} {f[3]:7.3f} {f[4]:7.3f} {f[5]:6.2f} {f[6]:6.2f} {f[7]:6.2f}")
    print(f"\nPar máximo  T2 = {mx['T2_max']:.3f} N m en theta2 = {mx['th_T2_max']:.0f}° (t = {mx['t_T2_max']:.2f} s)")
    print(f"Par mínimo  T2 = {mx['T2_min']:.3f} N m en theta2 = {mx['th_T2_min']:.0f}° (t = {mx['t_T2_min']:.2f} s)")
    print(f"Potencia: {mx['P_max']:.2f} W (máx.), {mx['P_min']:.2f} W (mín.)")
    print(f"|F_A| máx = {mx['FA_max']:.2f} N, |F_O2| máx = {mx['FO2_max']:.2f} N, "
          f"T_sup - T_inf entre {mx['dT_min']:.2f} y {mx['dT_max']:.2f} N")


if __name__ == "__main__":
    tabla = filas()
    guardar(tabla)
    imprimir(tabla, maximos())
