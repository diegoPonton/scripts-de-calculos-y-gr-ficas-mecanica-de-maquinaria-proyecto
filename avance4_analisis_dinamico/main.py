"""
Ejecuta todo el análisis dinámico del Avance 4 y genera los archivos del informe.

    python main.py

Salidas:
    resultados/tabla_dinamica.csv   tabla cada 30°
    resultados/tabla_dinamica.tex   filas de la Tabla 2 del informe
    resultados/valores.tex          números citados en el informe
    figuras/*.png, figuras/*.pdf    figuras del informe
"""
import os

import numpy as np

import datos_dinamica as dd
import estudio_dinamico
import tabla_dinamica
import graficas_dinamica
import verificacion_dinamica

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados")


def sci(x):
    m, e = f"{x:.1e}".split("e")
    return f"{m}\\times10^{{{int(e)}}}"


def escribir_valores(d, mx, ver):
    n = np.linalg.norm
    v = {
        # datos
        "mdos": f"{dd.M2:.3f}", "mg": f"{dd.M_GRIPPER:.3f}", "mc": f"{dd.M_CARGA:.3f}",
        "mtres": f"{dd.M3:.3f}", "msin": f"{dd.M2 + dd.M_GRIPPER:.3f}",
        "bg": f"{dd.B_GRIPPER * 1000:.0f}", "bc": f"{dd.B_CARGA * 1000:.0f}",
        "mb": f"{dd.MB3:.3f}", "IOdos": f"{dd.I_O2 * 1e3:.3f}", "J": f"{dd.J * 1e3:.2f}",
        "Jdec": f"{dd.J:.5f}", "K": f"{dd.K:.3f}", "rm": f"{dd.R_M:.3f}",
        # posición de estudio
        "t": f"{d['t']:.3f}", "w": f"{d['omega2']:.3f}", "a": f"{d['alpha2']:.3f}",
        "aAx": f"{d['a_A'][0]:.3f}", "aAy": f"{d['a_A'][1]:.3f}",
        "aGx": f"{d['a_G2'][0]:.3f}", "aGy": f"{d['a_G2'][1]:.3f}",
        "Tin": f"{d['T2_inercia']:.3f}", "Tgr": f"{d['T2_gravedad']:.3f}", "Tdos": f"{d['T2']:.3f}",
        "FAx": f"{d['F_A'][0]:.3f}", "FAy": f"{d['F_A'][1]:.3f}", "FA": f"{n(d['F_A']):.3f}",
        "FOx": f"{d['F_O2'][0]:.3f}", "FOy": f"{d['F_O2'][1]:.3f}", "FO": f"{n(d['F_O2']):.3f}",
        "gay": f"{dd.G + d['a_A'][1]:.3f}", "dT": f"{d['dT']:.2f}", "P": f"{d['P']:.2f}",
        # máximos
        "Tmax": f"{mx['T2_max']:.3f}", "thTmax": f"{mx['th_T2_max']:.0f}", "tTmax": f"{mx['t_T2_max']:.2f}",
        "Tmaxkgcm": f"{mx['T2_max'] / 9.81 * 100:.1f}",
        "Tmin": f"{mx['T2_min']:.3f}", "thTmin": f"{mx['th_T2_min']:.0f}",
        "Pmax": f"{mx['P_max']:.2f}", "FAmax": f"{mx['FA_max']:.2f}", "FOmax": f"{mx['FO2_max']:.2f}",
        "dTmin": f"{mx['dT_min']:.1f}", "dTmax": f"{mx['dT_max']:.1f}", "pretension": f"{mx['dT_max'] / 2:.1f}",
        "Jamax": f"{dd.J * 2 * np.pi * np.deg2rad(300) / 9:.3f}",
        # verificación
        "errpar": sci(ver["err_par"]), "errenergia": sci(ver["err_energia"]),
    }
    lineas = ["% Generado por main.py - no editar a mano"]
    lineas += [f"\\newcommand{{\\d{k}}}{{{val}}}" for k, val in v.items()]
    with open(os.path.join(CARPETA, "valores.tex"), "w", encoding="utf8") as fh:
        fh.write("\n".join(lineas) + "\n")


def main():
    os.makedirs(CARPETA, exist_ok=True)
    d = estudio_dinamico.calcular()
    estudio_dinamico.imprimir(d)

    print("\n" + "=" * 64 + "\nRESULTADOS CADA 30°\n" + "=" * 64)
    tabla = tabla_dinamica.filas()
    mx = tabla_dinamica.maximos()
    tabla_dinamica.guardar(tabla)
    tabla_dinamica.imprimir(tabla, mx)

    print()
    ver = verificacion_dinamica.ejecutar()
    print()
    graficas_dinamica.generar_todas()
    escribir_valores(d, mx, ver)
    print(f"Resultados guardados en {CARPETA}")


if __name__ == "__main__":
    main()
