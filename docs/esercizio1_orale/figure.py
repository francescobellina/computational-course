"""Figure del documento sull'Esercizio 1, dai dati salvati da estrai_dati.py.

uv run python docs/esercizio1_orale/figure.py
"""

import pickle
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.collections import LineCollection
from matplotlib.colors import to_rgb
from matplotlib.ticker import FuncFormatter, NullFormatter

from computational_course.md import assign_vel, instantaneous_T, kinetic_energy
from computational_course.md_p7 import lj_p7_model, remove_angular_momentum, run_nve

QUI = Path(__file__).resolve().parent
USCITA = QUI / "figure"
D = pickle.loads((QUI.parents[1] / "data" / "processed" / "esercizio1_orale.pkl").read_bytes())

for f in Path("/usr/local/texlive/2026/texmf-dist/fonts/opentype/public/lm").glob("lmroman10-*.otf"):
    font_manager.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Latin Modern Roman", "DejaVu Serif"], "mathtext.fontset": "cm",
    "font.size": 10, "axes.titlesize": 10, "legend.fontsize": 8.5, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.linewidth": 0.6,  # assi chiusi su tutti i lati
    "axes.grid": True, "grid.color": "#E6E9EC", "grid.linewidth": 0.6, "axes.axisbelow": True,
    "axes.formatter.use_mathtext": True,
    "lines.linewidth": 1.4, "lines.markersize": 5, "legend.frameon": False,
    "figure.constrained_layout.use": True, "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
    "pdf.fonttype": 3,
})  # fmt: skip
BLU, VERDE, ARANCIO, ROSSO = "#2B62A3", "#1F9E8A", "#D08A2A", "#B43A3A"
GRIGIO, NERO = "#66717D", "#20252B"
T_STILE = {30.0: (BLU, "o"), 300.0: (VERDE, "s"), 1200.0: (ARANCIO, "^"), 2500.0: (ROSSO, "D")}
CLUSTER, BULK = {"color": BLU, "marker": "s"}, {"color": VERDE, "marker": "o"}
EPS, SIG, RP, RC, A = 0.345, 2.644, 4.2, 4.5, 4.1604
MASSA = 108.0 * 1.66e-27 / 16.0  # Ag, eV s²/Å²
ATOMO = {"centro": ARANCIO, "vertice": "#7B4FA3"}
EN = {"centro": "center", "vertice": "vertex"}


def salva(fig, nome):
    fig.savefig(USCITA / f"{nome}.pdf")
    fig.savefig(USCITA / f"{nome}.png", dpi=200)  # per le slide
    plt.close(fig)


def asse_log(ax, valori):
    ax.set_xscale("log")
    ax.set_xticks(valori)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}"))
    ax.xaxis.set_minor_formatter(NullFormatter())


def lj(r):
    return 4 * EPS * ((SIG / r) ** 12 - (SIG / r) ** 6)


def potenziale():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 2.75), width_ratios=[1.15, 1])
    p7 = np.polynomial.polynomial.polyval
    r = np.linspace(2.55, 5.4, 800)
    a.plot(r, lj(r), color=GRIGIO, ls=":", label="LJ, no cutoff")
    r1, r2 = np.linspace(2.55, RP, 500), np.linspace(RP, RC, 200)
    a.plot(np.r_[r1, r2, [5.4]], np.r_[lj(r1), p7(r2, D["P7"]), [0]], color=BLU, label="with $P_7$ junction")
    for x, t in ((A / 2**0.5, "1st"), (A, "2nd"), (A * 1.5**0.5, "3rd")):
        a.axvline(x, color=GRIGIO, lw=0.7, ls="--")
        a.text(x, 0.215, t, ha="center", va="bottom", fontsize=8.5, color=GRIGIO)
    a.set(xlim=(2.5, 5.4), ylim=(-0.38, 0.21), xlabel="$r$ [Å]", ylabel=r"$\phi(r)$ [eV]")
    a.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="none", framealpha=1)
    z1, z2 = np.linspace(4.05, RP, 50), np.linspace(RP, RC, 200)
    b.axvspan(RP, RC, color="#E8EFF7", lw=0)
    zn = np.linspace(4.05, RC, 100)
    b.plot(np.r_[zn, RC, 4.65], np.r_[lj(zn), 0, 0], color=ROSSO, ls="--", label="sharp cutoff")
    b.plot(np.r_[z1, z2, 4.65], np.r_[lj(z1), p7(z2, D["P7"]), 0], color=BLU, label="$P_7$ junction")
    b.axvline(A, color=GRIGIO, lw=0.7, ls="--")
    b.annotate("0.054 eV\njump", (RC, -0.03), (4.53, -0.047), fontsize=8.5, color=NERO)
    b.text(RP, 0.009, "$r_p$", ha="center")
    b.text(RC, 0.009, "$r_c$", ha="center")
    b.set(xlim=(4.05, 4.68), ylim=(-0.098, 0.018), xlabel="$r$ [Å]", ylabel=r"$\phi(r)$ [eV]")
    b.legend(loc="lower right")
    salva(fig, "01_potenziale")


def passo():
    fig, assi = plt.subplots(1, 2, figsize=(6.5, 3.2), sharey=True)
    dts = np.array(D["DTS_FS"])
    for ax, nome, titolo in zip(assi, ("P7", "netto"), ("$P_7$ junction", "Sharp cutoff")):
        ax.axhspan(1e-9, 1e-5, color="#EEF1F4", lw=0, zorder=0)
        ax.axhline(1e-5, color=GRIGIO, ls="--", lw=1)
        for t, (c, m) in T_STILE.items():
            de = np.array([r["dE"] for r in D["scan"][nome][t]])
            peggiore = np.where(np.isfinite(de).all(axis=1), de.max(axis=1), np.nan)
            ax.plot(dts, peggiore, color=c, marker=m, ms=4, label=f"{t:g} K")
        asse_log(ax, [1, 2, 3, 5, 8, 12, 20])
        ax.set(yscale="log", ylim=(1e-8, 1e1), xlabel=r"$\Delta t$ [fs]", title=titolo)
    assi[0].set_ylabel(r"$\delta E/|\langle E\rangle|$ (worst seed)")
    assi[0].text(1.0, 1.25e-5, "threshold $10^{-5}$", fontsize=8.5, color=GRIGIO, va="bottom")
    fig.legend(*assi[0].get_legend_handles_labels(), title="$T_{ini}$", loc="outside right center")
    salva(fig, "02_passo")


def distanze():
    """Distanza tra secondi vicini con lo sharp cutoff (1 fs, 8000 step, primo seed del notebook)."""
    coppie = np.linalg.norm(D["pos0"][:, None] - D["pos0"][None], axis=-1)
    i, j = np.where(np.triu((coppie > 3.5) & (coppie < RC), 1))
    fig, ax = plt.subplots(figsize=(5.2, 2.7))
    for t in (30.0, 300.0, 1200.0):
        vel = remove_angular_momentum(D["pos0"], assign_vel(256, MASSA, t, seed=33282739), MASSA)
        vel *= np.sqrt(t / instantaneous_T(kinetic_energy(vel, MASSA), 256))
        run = run_nve(D["pos0"], vel, MASSA, 1e-15, 8000, lj_p7_model(SIG, EPS, RC), sample_every=5)
        r = np.linalg.norm(run["frames"][:, i] - run["frames"][:, j], axis=-1).ravel()
        print(f"{t:g} K: {run['n_cross']} crossings, r = {r.mean():.2f} +- {r.std():.2f} A, max {r.max():.2f} A")
        h, bordi = np.histogram(r, bins=np.linspace(3.5, 5.2, 171), density=True)
        n = run["n_cross"]
        ax.stairs(np.where(h > 0, h, np.nan), bordi, color=T_STILE[t][0], lw=1.3, baseline=None,
                  label=f"{t:g} K: {n} crossings")  # fmt: skip
    ax.axvline(RC, color=NERO, ls="--", lw=1)
    ax.text(RC + 0.02, 3e-4, "$r_c$", va="center")
    ax.set(yscale="log", ylim=(1e-4, 30), xlim=(3.5, 5.2), xlabel="second-neighbor distance [Å]",
           ylabel="probability density [Å$^{-1}$]")  # fmt: skip
    ax.legend(title="$T_{ini}$, sharp cutoff", loc="upper right")
    salva(fig, "02b_second_neighbors")


def cluster_3d(file):
    """Cluster con i due atomi scelti (OVITO, OSPRay).

    L'ottante davanti all'atomo al centro è tolto, per vederlo. I primi vicini
    dei due atomi hanno lo stesso colore, più chiaro.
    """
    from ovito.data import DataCollection, Particles
    from ovito.pipeline import Pipeline, StaticSource
    from ovito.vis import OSPRayRenderer, Viewport

    pos, scelti = D["pos0"], D["ATOMI"]
    centro, vertice = scelti["centro"], scelti["vertice"]
    verso_camera = np.sign(pos[vertice] - pos.mean(axis=0)) * [1, 1, -1]  # spigolo sopra il vertice
    visibile = ~np.all((pos - pos[centro]) * verso_camera > -0.1, axis=1)
    visibile[centro] = True
    colore = np.tile(to_rgb("#D6DAE0"), (len(pos), 1))
    for k, vicini, atomo in ((centro, "#F3CF95", "#E88E14"), (vertice, "#D3BCE8", "#7440AD")):
        d = np.linalg.norm(pos - pos[k], axis=1)
        colore[(d > 0.1) & (d < 3.2)] = to_rgb(vicini)
        colore[k] = to_rgb(atomo)

    particelle = Particles()
    raggio = np.full(len(pos), 1.42)
    for nome, v in (("Position", pos), ("Color", colore), ("Radius", raggio)):
        particelle.create_property(nome, data=v[visibile])
    dati = DataCollection()
    dati.objects.append(particelle)
    pipeline = Pipeline(source=StaticSource(data=dati))
    pipeline.add_to_scene()
    vista = Viewport(
        type=Viewport.Type.Perspective, fov=np.radians(22), camera_dir=-verso_camera * np.array([1.0, 0.72, 0.62])
    )
    vista.zoom_all(size=(1600, 1600))
    luce = OSPRayRenderer(
        samples_per_pixel=8, denoising_enabled=True, material_shininess=30, material_specular_brightness=0.08,
        ambient_brightness=1.0,
    )  # fmt: skip
    vista.render_image(filename=str(file), size=(1600, 1600), background=(1, 1, 1), renderer=luce)
    pipeline.remove_from_scene()
    img = plt.imread(file)
    righe, colonne = np.where(img[..., :3].min(axis=2) < 0.97)  # taglia il margine bianco
    plt.imsave(file, img[righe.min() - 20 : righe.max() + 21, colonne.min() - 20 : colonne.max() + 21].copy(order="C"))


def traiettorie():
    png = USCITA / "03_cluster_3d.png"
    cluster_3d(png)
    fig, assi = plt.subplot_mosaic(
        [["3d", "c30", "v30"], ["3d", "c2500", "v2500"]], figsize=(7.4, 3.9), width_ratios=[1.75, 1, 1]
    )
    assi["3d"].imshow(plt.imread(png))
    assi["3d"].axis("off")
    assi["3d"].set_title("Selected atoms")
    for nome, testo in (("centro", "center: 12 nearest neighbors"), ("vertice", "vertex: 3 nearest neighbors")):
        assi["3d"].plot([], [], "o", color=ATOMO[nome], ms=8, label=testo)
    assi["3d"].legend(loc="upper center", bbox_to_anchor=(0.5, 0.0))
    for t in (30.0, 2500.0):
        tr = {n: D["frames"][(t, n)] - D["pos0"][k] for n, k in D["ATOMI"].items()}
        lim = 1.08 * max(np.abs(d[:, :2]).max() for d in tr.values())
        for nome, d in tr.items():
            ax = assi[f"{nome[0]}{t:g}"]
            ax.plot(d[:, 0], d[:, 1], lw=0.35, color=ATOMO[nome], rasterized=True)
            ax.plot(0, 0, "+", color=NERO, ms=8, mew=1.2)
            rms = D["tab_traj"][f"{t:g} K, {nome}"]["rms attorno alla posizione media [Å]"]
            ax.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal", xlabel=r"$\Delta x$ [Å]",
                   ylabel=r"$\Delta y$ [Å]", title=f"{EN[nome]}, {t:g} K\nrms {rms} Å")  # fmt: skip
    salva(fig, "03_traiettorie")


def discesa():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 2.3))
    a.plot(np.array(D["energia"]) - D["e_min"], color=BLU)
    a.set(xlabel="iterations", ylabel=r"$E-E_{min}$ [eV]", ylim=(0, None))
    b.semilogy(D["forza_max"], color=BLU)
    b.axhline(1e-3, color=GRIGIO, ls="--", lw=1)
    b.text(5, 1.1e-3, "threshold 0.001 eV/Å", fontsize=8.5, color=GRIGIO, va="bottom")
    b.set(xlabel="iterations", ylabel=r"$\max|\mathbf{F}|$ [eV/Å]")
    salva(fig, "04_steepest_descent")


def temperatura():
    ti, t1 = np.array(D["T_P2"]), np.array(D["T_P1"])
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.0))
    a.plot([0, 2600], [0, 1300], "--", color=GRIGIO, lw=1, label="$T_{ini}/2$")
    a.errorbar(ti, D["t_med"], D["t_std"], **CLUSTER, capsize=2, label="point 2: from minimum")
    a.plot(t1, D["t_p1"], "o", color=ARANCIO, mfc="none", mew=1.4, ms=8, label="point 1: from lattice")
    a.set(xlim=(0, 2600), ylim=(0, 1350), xlabel="$T_{ini}$ [K]", ylabel=r"$\langle T\rangle$ [K]")
    a.legend(loc="upper left")
    b.axhline(1, color=GRIGIO, ls="--", lw=1)
    b.errorbar(ti, D["t_med"] / (ti / 2), D["t_std"] / (ti / 2), **CLUSTER, capsize=2)
    b.plot(t1, D["t_p1"] / (t1 / 2), "o", color=ARANCIO, mfc="none", mew=1.4, ms=8)
    asse_log(b, [30, 100, 300, 1000, 2500])
    b.set(xlabel="$T_{ini}$ [K]", ylabel=r"$\langle T\rangle\,/\,(T_{ini}/2)$")
    salva(fig, "05_temperatura_cluster")


def meccanismi():
    ti = np.array(D["T_P2"])
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    ax.axhline(1, color=GRIGIO, ls="--", lw=1)
    ax.plot(D["t3_med"], D["t3_med"] / (ti / 2), **BULK, label="bulk, $P_7$ junction")
    ax.plot(D["t_med"], D["t_med"] / (ti / 2), **CLUSTER, label="cluster, $P_7$ junction")
    ax.plot(D["t_lj"], D["r_lj"], color=ROSSO, marker="^", label="cluster, LJ with $r_c$ = 8 Å")
    ax.set(xlim=(0, 1330), ylim=(0.84, 1.06), xlabel=r"$\langle T\rangle$ [K]",
           ylabel=r"$\langle T\rangle\,/\,(T_{ini}/2)$")  # fmt: skip
    ax.legend(loc="lower left")
    salva(fig, "06_meccanismi")


def bulk():
    ti = np.array(D["T_P2"])
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.0))
    a.plot([0, 2600], [0, 1300], "--", color=GRIGIO, lw=1, label="$T_{ini}/2$")
    b.axhline(1, color=GRIGIO, ls="--", lw=1)
    for m, s, stile, nome in ((D["t3_med"], D["t3_std"], BULK, "periodic bulk"),
                              (D["t_med"], D["t_std"], CLUSTER, "cluster (point 2)")):  # fmt: skip
        a.errorbar(ti, m, s, **stile, capsize=2, label=nome)
        b.errorbar(ti, m / (ti / 2), s / (ti / 2), **stile, capsize=2)
    a.set(xlim=(0, 2600), ylim=(0, 1350), xlabel="$T_{ini}$ [K]", ylabel=r"$\langle T\rangle$ [K]")
    a.legend(loc="upper left")
    asse_log(b, [30, 100, 300, 1000, 2500])
    b.set(xlabel="$T_{ini}$ [K]", ylabel=r"$\langle T\rangle\,/\,(T_{ini}/2)$")
    salva(fig, "07_bulk_e_cluster")


def ampiezza():
    t, u, p = D["t3_med"], D["u2_med"], D["PEND_ARM"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.0))
    x = np.array([0, 1330])
    a.plot(x, p * x, "--", color=GRIGIO, lw=1, label="harmonic limit")
    a.errorbar(t, u, D["u2_std"], ls="none", **BULK, capsize=2, label="bulk, MD")
    a.set(xlim=(0, 1330), ylim=(0, 0.04), xlabel=r"$\langle T\rangle$ [K]", ylabel=r"$\langle u^2\rangle$ [Å$^2$]")
    a.legend(loc="upper left")
    b.axhline(1, color=GRIGIO, ls="--", lw=1)
    b.plot(t, u / (p * t), **BULK, label="timesteps of point 1")
    v = D["u2_2fs"].mean(axis=0)
    b.plot(v[1], v[0] / (p * v[1]), "D", color=ROSSO, ms=6, label=r"30 K with $\Delta t$ = 2 fs")
    asse_log(b, [15, 50, 150, 500, 1300])
    b.set(xlabel=r"$\langle T\rangle$ [K]", ylabel=r"$\langle u^2\rangle/\langle u^2\rangle_{harm}$", ylim=(0.75, 1.15))
    b.legend(loc="upper right")
    salva(fig, "08_ampiezza")


def adatomo():
    fig, assi = plt.subplots(1, 2, figsize=(6.5, 3.7))
    tr = {n: L["run"]["traiettoria"] for n, L in D["lastre"].items()}
    for ax, (nome, L) in zip(assi, D["lastre"].items()):
        xy, box = tr[nome][:, :2], np.array(L["box"])
        centro, semi = (xy.min(0) + xy.max(0)) / 2, max(np.ptp(xy, axis=0)) / 2 + 2.2
        lo, hi = centro - semi, centro + semi
        sfondo = np.vstack([L["pos_min"][L["piani"][0], :2] + box * [i, j] for i in range(-3, 4) for j in range(-3, 4)])
        ok = np.all((sfondo > lo - 1.5) & (sfondo < hi + 1.5), axis=1)
        for c in sfondo[ok]:
            ax.add_patch(plt.Circle(c, A / 8**0.5, fc="#F1F2F3", ec="#C9CED3", lw=0.5, zorder=1))
        lc = LineCollection(np.stack([xy[:-1], xy[1:]], axis=1), cmap="viridis_r", lw=0.6, zorder=2, rasterized=True)
        lc.set_array(L["run"]["t_ps"][:-1])
        ax.add_collection(lc)
        ax.plot(*xy[0], "*", color=NERO, mec="white", mew=0.6, ms=13, zorder=4, label="start")
        ax.plot(*xy[-1], "X", color=ROSSO, mec="white", mew=0.6, ms=9, zorder=4, label="end")
        ax.grid(False)
        ax.set(xlim=(lo[0], hi[0]), ylim=(lo[1], hi[1]), aspect="equal", xlabel="$x$ [Å]", ylabel="$y$ [Å]",
               title=f"{nome} surface")  # fmt: skip
    fig.colorbar(lc, ax=assi, label="$t$ [ps]", shrink=0.7, aspect=28, location="right")
    fig.legend(*assi[0].get_legend_handles_labels(), loc="outside lower center", ncols=2)
    salva(fig, "09_adatomo_xy")

    fig, assi = plt.subplots(2, 1, figsize=(6.3, 3.9), sharex=True)
    for ax, (nome, L), c in zip(assi, D["lastre"].items(), (BLU, ROSSO)):
        d = np.linalg.norm(tr[nome][:, :2] - tr[nome][0, :2], axis=1)
        ax.plot(L["run"]["t_ps"], d, color=c, lw=0.6)
        ax.axvspan(0, 3, color="#E6E9EC", lw=0)
        ax.set(ylabel="distance [Å]", xlim=(0, 250), ylim=(0, None),
               title=f"{nome}: {L['run']['salti']} hops, hop length {L['salto']:.2f} Å")  # fmt: skip
    assi[1].set_xlabel("$t$ [ps]")
    salva(fig, "10_adatomo_distanza")


if __name__ == "__main__":
    for f in (potenziale, passo, distanze, traiettorie, discesa, temperatura, meccanismi, bulk, ampiezza, adatomo):
        f()
