"""Riesegue le celle di codice di notebooks/esame/esercizio1.ipynb e salva gli array dei grafici.

Il notebook non viene modificato: se ne legge il codice e lo si esegue qui, senza
mostrare figure. Serve perché il notebook salva le figure ma non i dati.

    uv run python docs/esercizio1_orale/estrai_dati.py     # circa 10 minuti
"""

import json
import pickle
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import IPython.display
import pandas as pd
from pandas.io.formats.style import Styler

QUI = Path(__file__).resolve().parent
NOTEBOOK = QUI.parents[1] / "notebooks" / "esame" / "esercizio1.ipynb"
USCITA = QUI.parents[1] / "data" / "processed" / "esercizio1_orale.pkl"
DA_SALVARE = [
    "T_P1", "T_P2", "DTS_FS", "DT_OTT", "scan", "ATOMI", "coord", "pos0", "pos_min",
    "energia", "forza_max", "t_med", "t_std", "t_p1", "delta_u", "delta_t", "e_min", "e_bulk",
    "t3_med", "t3_std", "u2_med", "u2_std", "pendenza", "intercetta", "PEND_ARM", "u2_2fs",
    "t_lj", "r_lj", "A_lj", "tab_traj", "ti_cl", "tm_cl", "ti_bu", "tm_bu", "P7", "omega2",
]  # fmt: skip

tabelle = []


def display(*oggetti, **_):
    for o in oggetti:
        if isinstance(o, Styler):
            tabelle.append((o.caption, o.data))
            print(f"\n{o.caption}\n{o.data.to_string()}", flush=True)
        elif isinstance(o, pd.DataFrame):
            print(o.to_string(), flush=True)


IPython.display.display = display
celle = json.loads(NOTEBOOK.read_text())["cells"]
ns = {"__name__": "__main__"}
for i, cella in enumerate(celle):
    if cella["cell_type"] == "code":
        print(f"--- cella {i}", flush=True)
        exec(compile("".join(cella["source"]), f"cella_{i}", "exec"), ns)  # noqa: S102 (codice del progetto)
        ns["plt"].close("all")

dati = {k: ns[k] for k in DA_SALVARE}
dati["frames"] = {
    (t, nome): ns["traiettorie"][t]["res"]["frames"][:, k]
    for t in (30.0, 2500.0)
    for nome, k in ns["ATOMI"].items()
}
dati["punto2"] = {t: v["runs"] for t, v in ns["punto2"].items()}
dati["punto3"] = {t: v["runs"] for t, v in ns["punto3"].items()}
dati["lastre"] = {
    nome: {k: v for k, v in L.items() if k != "modello"} for nome, L in ns["LASTRE"].items()
}
dati["tabelle"] = tabelle
USCITA.write_bytes(pickle.dumps(dati))
print("salvato", USCITA)
