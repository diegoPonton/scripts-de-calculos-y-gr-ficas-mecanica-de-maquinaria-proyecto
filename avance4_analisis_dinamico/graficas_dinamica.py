"""
Gráficas del informe del Avance 4.

    figuras/fig_dcl        Figura 1: diagramas de cuerpo libre del brazo y del gripper
    figuras/fig_dinamica   Figura 2: par del motor y fuerzas durante la maniobra

Uso:  python graficas_dinamica.py
"""
import os

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, Polygon, Arc

from datos_dinamica import B_GRIPPER, B_CARGA
from dinamica import newton_euler
from estudio_dinamico import calcular as calcular_estudio
from parametros import L, R_TRASERA, E, T   # Avance 3

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figuras")
R = R_TRASERA
C1, C2, C3 = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GRID = "#0b0b0b", "#52514e", "#d9d8d4"
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["DejaVu Serif"], "mathtext.fontset": "cm",
    "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "axes.linewidth": 0.6,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5,
    "xtick.color": INK2, "ytick.color": INK2, "lines.linewidth": 1.6,
    "legend.frameon": False, "savefig.dpi": 200,
})


def guardar(fig, nombre):
    os.makedirs(CARPETA, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(CARPETA, f"{nombre}.{ext}"), bbox_inches="tight")
    plt.close(fig)


def flecha(ax, p0, p1, color, texto=None, off=(0, 0), ha="left", lw=1.6):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=11,
                                 color=color, lw=lw, zorder=6))
    if texto:
        ax.text(p1[0] + off[0], p1[1] + off[1], texto, color=INK, fontsize=10, ha=ha, va="center")


def limpiar(ax):
    ax.set_aspect("equal")
    ax.grid(False)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)


def figura_dcl():
    th = np.deg2rad(35.0)
    u = np.array([np.cos(th), np.sin(th)])
    n = np.array([-u[1], u[0]])
    A = L * u
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.4), gridspec_kw=dict(width_ratios=[1.15, 1]))

    # (a) Eslabón 2: brazo
    ax = axs[0]
    ax.plot([0, A[0]], [0, A[1]], color=INK, lw=5, solid_capstyle="round", zorder=3)
    for p in ((0, 0), A):
        ax.add_patch(Circle(p, 6, fc="white", ec=INK, lw=1.0, zorder=4))
    G2 = A / 2
    ax.plot(*G2, "o", ms=4, color=INK, zorder=5)
    ax.text(G2[0] - 8, G2[1] + 12, "$G_2$", fontsize=10, ha="right")
    ax.text(-12, 10, "$O_2$", fontsize=10, ha="right", va="bottom")
    ax.text(A[0] + 2, A[1] + 14, "$A$", fontsize=10)
    flecha(ax, (0, 0), (65, 0), C1, "$F_{O2x}$", (4, 0))
    flecha(ax, (0, 0), (0, 65), C1, "$F_{O2y}$", (4, 6))
    flecha(ax, A, A + (-65, 0), C2, "$F_{Ax}$", (-4, 0), "right")
    flecha(ax, A, A + (0, -65), C2, "$F_{Ay}$", (6, -2))
    flecha(ax, G2, G2 + (0, -60), INK2, "$m_2 g$", (6, -2))
    ax.add_patch(Arc((0, 0), 70, 70, theta1=200, theta2=330, color=C3, lw=1.6, zorder=6))
    ax.add_patch(FancyArrowPatch((30.3, -17.5), (33.5, -10), arrowstyle="-|>", mutation_scale=10,
                                 color=C3, lw=1.6, zorder=6))
    ax.text(44, -34, "$T_2$", fontsize=10)
    ax.set_xlim(-60, 285)
    ax.set_ylim(-75, 200)
    limpiar(ax)
    ax.set_title("(a) Eslabón 2: brazo", fontsize=9)

    # (b) Eslabón 3: polea delantera + gripper + carga (dibujado con A en el origen)
    ax = axs[1]
    ax.add_patch(Circle((0, 0), R, fc="white", ec=INK, lw=1.0, zorder=3))
    ax.plot([-R, R], [0, 0], color=INK, lw=0.7, zorder=4)
    ax.add_patch(Rectangle((R, -3), 55 - R, 6, fc="white", ec=INK, lw=0.8, zorder=3))
    ax.add_patch(Rectangle((55, -22), 14, 44, fc="white", ec=INK, lw=0.8, zorder=3))
    for sg in (1, -1):
        ax.add_patch(Polygon([[69, sg * 8], [69, sg * 20], [E, sg * 16], [E, sg * 10]],
                             closed=True, fc="white", ec=INK, lw=0.8, zorder=3))
    ax.add_patch(Rectangle((B_CARGA * 1000 - 18, -8), 36, 16, fc="#e9e8e4", ec=INK2, lw=0.8, zorder=2))
    ax.plot(0, 0, "o", ms=3.5, color=INK, zorder=5)
    ax.text(4, 3, "$A$", fontsize=9, ha="left", va="bottom", zorder=8)
    # ramales de la correa: tiran hacia la polea trasera (dirección -u)
    for sg, nombre in ((1, "$T_{sup}$"), (-1, "$T_{inf}$")):
        p = sg * R * n
        flecha(ax, p, p - 60 * u, C1, nombre, (-4, 4 * sg), "right")
    flecha(ax, (0, 0), (48, 0), C2, None)
    ax.text(26, -6, "$F_{Ax}$", fontsize=10, va="top")
    flecha(ax, (0, 0), (0, 55), C2, "$F_{Ay}$", (4, 4))
    xg, xc = B_GRIPPER * 1000, B_CARGA * 1000
    for x, nombre in ((xg, "$m_g g$"), (xc, "$m_c g$")):
        ax.plot(x, 0, "o", ms=3.5, color=INK, zorder=7)
        flecha(ax, (x, 0), (x, -50), INK2, nombre, (4, -2))
    for x, nombre, y in ((xg, "$b_g$", -62), (xc, "$b_c$", -74)):
        ax.annotate("", xy=(x, y), xytext=(0, y), arrowprops=dict(arrowstyle="<->", color=INK2, lw=0.7))
        ax.text(x / 2, y - 3, nombre, fontsize=9, ha="center", va="top")
    ax.plot([0, 0], [-80, -14], color=INK2, lw=0.5, ls=":")
    ax.set_xlim(-95, 175)
    ax.set_ylim(-90, 75)
    limpiar(ax)
    ax.set_title("(b) Eslabón 3: polea delantera, gripper y carga", fontsize=9)
    fig.tight_layout()
    guardar(fig, "fig_dcl")


def figura_dinamica(n=3001):
    tt = np.linspace(0, T, n)
    ds = [newton_euler(t) for t in tt]
    t35 = calcular_estudio()["t"]
    fig, axs = plt.subplots(2, 1, figsize=(6.4, 4.8), sharex=True)
    ax = axs[0]
    ax.plot(tt, [d["T2"] for d in ds], color=C1, label=r"$T_2$ total")
    ax.plot(tt, [d["T2_gravedad"] for d in ds], color=C2, lw=1.2, ls="--", label=r"gravedad $K\cos\theta_2$")
    ax.plot(tt, [d["T2_inercia"] for d in ds], color=C3, lw=1.2, ls="-.", label=r"inercia $J\alpha_2$")
    ax.set_ylabel("Par del motor [N m]")
    ax.legend(loc="lower left", fontsize=8)
    ax = axs[1]
    ax.plot(tt, [np.linalg.norm(d["F_O2"]) for d in ds], color=C1, label=r"$|\mathbf{F}_{O2}|$")
    ax.plot(tt, [np.linalg.norm(d["F_A"]) for d in ds], color=C2, label=r"$|\mathbf{F}_A|$")
    ax.plot(tt, [d["dT"] for d in ds], color=C3, label=r"$T_{sup}-T_{inf}$")
    ax.set_ylabel("Fuerza [N]")
    ax.set_xlabel("t [s]")
    ax.set_ylim(0, None)
    ax.legend(loc="center left", fontsize=8, ncol=1, bbox_to_anchor=(0.0, 0.62))
    for a in axs:
        a.axhline(0, color=INK2, lw=0.5)
        a.axvline(t35, color=INK2, lw=0.6, ls=":")
    fig.align_ylabels(axs)
    fig.tight_layout()
    guardar(fig, "fig_dinamica")


def generar_todas():
    figura_dcl()
    figura_dinamica()
    print(f"Figuras guardadas en {CARPETA}")


if __name__ == "__main__":
    generar_todas()
