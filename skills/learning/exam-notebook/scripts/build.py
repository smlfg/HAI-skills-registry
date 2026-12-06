"""Baut und validiert ein Prüfungs-Notebook aus einem Generator-Ordner.

Aufruf (Generator-Ordner = Arbeitsverzeichnis mit kurs.py und ex_*.py):
    MPLBACKEND=Agg python3 -I -W ignore build.py <generator-ordner> <ziel.ipynb> [--teil]

--teil: baut auch unvollständige Themen (< 10 Aufgaben) und zeigt nur Lauf (a)/(b).
"""
import importlib
import pathlib
import sys
import textwrap

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import core  # noqa: E402

gen = pathlib.Path(sys.argv[1]).resolve()
ziel = sys.argv[2]
sys.path.insert(0, str(gen))

kurs = importlib.import_module("kurs")
themen = []
for datei in sorted(gen.glob("ex_*.py")):
    if datei.stem == "ex_mock":
        continue
    m = importlib.import_module(datei.stem)
    themen.append((m.A[0].thema, m.THEORIE, m.A))
mock = importlib.import_module("ex_mock").A if (gen / "ex_mock.py").exists() else []

nb = core.baue_notebook(
    kurs.INTRO, themen, getattr(kurs, "MOCK_INTRO", ""), mock, kurs.SCHLUSS,
    themen_namen=kurs.THEMEN_NAMEN,
    imports=getattr(kurs, "IMPORTS", core.DEFAULT_IMPORTS),
    extra=getattr(kurs, "EXTRA", ""),
)
text = core.schreibe(nb, ziel)
alle = [a for _, _, aufg in themen for a in aufg] + mock

if "--teil" in sys.argv:
    ns, fehler, _ = core.fuehre_aus(nb)
    print("(a) ungefangene Fehler:", fehler)
    print("(a) ohne Lösung fertig (soll leer sein):", [k for k, v in ns["_FORTSCHRITT"].items() if v["fertig"]])
    ersatz = {a.id: textwrap.dedent(a.ref).strip() for a in alle}
    ns, fehler, out = core.fuehre_aus(nb, ersatz)
    print("(b) ungefangene Fehler:", fehler)
    print("\n".join(z for z in out.splitlines() if z.startswith(("❌", "   ", "⏳"))))
    print("(b) fertig:", sum(v["fertig"] for v in ns["_FORTSCHRITT"].values()), "/", len(alle))
else:
    for zeile in core.validiere(nb, alle, text):
        print(zeile)
    print("ALLE PRÜFUNGEN GRÜN:", ziel)
