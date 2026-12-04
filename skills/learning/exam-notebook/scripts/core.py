"""exam-notebook Generator-Kern: Aufgabenmodell, Setup-Zelle, Notebook-Bau, Validierung.

Referenzlösungen leben nur im Generator-Ordner und werden nie ins Notebook geschrieben.
"""
from __future__ import annotations

import ast
import contextlib
import io
import json
import textwrap
from dataclasses import dataclass, field

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

STUFE_VON_NR = {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 4, 8: 4, 9: 5, 10: 6}


@dataclass
class Aufgabe:
    thema: str          # "T1".."T4" oder "MOCK"
    nr: int
    titel: str
    lernziel: str
    aufgabe: str        # Markdown
    erwartet: str       # Markdown (Ein-/Ausgabebeispiele)
    stub: str           # Code der Schülerzelle
    checks: str         # Python-Listeneinträge: ("Text", lambda: ...),
    ref: str            # Referenzlösung (ersetzt stub bei Validierung)
    hinweise: list[str] = field(default_factory=list)
    vor: str = ""       # Hilfscode, der vor pruefe(...) in der Prüfzelle steht

    @property
    def id(self) -> str:
        return f"{self.thema}-{self.nr:02d}"

    def check_code(self) -> str:
        body = textwrap.indent(textwrap.dedent(self.checks).strip(), "    ")
        vor = textwrap.dedent(self.vor).strip()
        head = f"# Prüfzelle {self.id} – nicht verändern, nur ausführen\n"
        return head + (vor + "\n\n" if vor else "") + f'pruefe("{self.thema}", {self.nr}, [\n{body}\n])'

    def anzahl_checks(self) -> int:
        tree = ast.parse(self.check_code())
        call = tree.body[-1].value
        return len(call.args[2].elts)


SETUP = r'''# === Setup – zuerst ausführen (Shift+Enter) ===========================
# Enthält nur Prüf-Werkzeuge und Fortschrittsanzeige – keine Lösungen.
import io
import math
import os
import random
import tempfile
import time
from datetime import date, datetime, timedelta

__IMPORTS__

# Optionale Bibliotheken: fehlen sie, sind die Namen None.
np = globals().get("np")
pd = globals().get("pd")
plt = globals().get("plt")

THEMEN = __THEMEN__
STUFEN = {
    1: "Grundverständnis",
    2: "Anwendung",
    3: "Konzept & Randfälle",
    4: "Debugging & Kombination",
    5: "Prüfungsniveau",
    6: "Transfer",
}
_STUFE_VON_NR = {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 4, 8: 4, 9: 5, 10: 6}
_ANZAHL_TESTS = __ANZAHL_TESTS__
_FORTSCHRITT = {}


__EXTRA__


def _gleich(ist, soll):
    """Vergleich, der mit float, NumPy und Pandas umgehen kann."""
    if pd is not None and (isinstance(ist, pd.DataFrame) or isinstance(soll, pd.DataFrame)):
        try:
            pd.testing.assert_frame_equal(ist, soll, check_dtype=False, check_index_type=False)
            return True
        except (AssertionError, TypeError):
            return False
    if pd is not None and (isinstance(ist, pd.Series) or isinstance(soll, pd.Series)):
        try:
            pd.testing.assert_series_equal(ist, soll, check_dtype=False, check_names=False,
                                           check_index_type=False)
            return True
        except (AssertionError, TypeError):
            pass
        try:  # gleiche Werte, nur anderer Index-dtype (z. B. UInt32 statt int64)
            pd.testing.assert_series_equal(ist.reset_index(drop=True), soll.reset_index(drop=True),
                                           check_dtype=False, check_names=False)
            return list(ist.index) == list(soll.index)
        except (AssertionError, TypeError, AttributeError):
            return False
    if np is not None and (isinstance(ist, np.ndarray) or isinstance(soll, np.ndarray)):
        a, b = np.asarray(ist), np.asarray(soll)
        if a.shape != b.shape:
            return False
        if a.dtype.kind in "fc" or b.dtype.kind in "fc":
            return bool(np.allclose(a, b, equal_nan=True))
        return bool(np.array_equal(a, b))
    if isinstance(ist, (list, tuple)) and isinstance(soll, (list, tuple)):
        return type(ist) is type(soll) and len(ist) == len(soll) and all(
            _gleich(x, y) for x, y in zip(ist, soll))
    if isinstance(ist, dict) and isinstance(soll, dict):
        return ist.keys() == soll.keys() and all(_gleich(ist[k], soll[k]) for k in soll)
    if isinstance(ist, float) or isinstance(soll, float):
        try:
            return math.isclose(ist, soll, rel_tol=1e-9, abs_tol=1e-9)
        except TypeError:
            return False
    return bool(ist == soll)


def erwarte(ist, soll, text=""):
    """Wirft AssertionError mit lesbarer Meldung, wenn ist != soll."""
    if not _gleich(ist, soll):
        raise AssertionError(f"{text} erwartet {soll!r}, erhalten {ist!r}".strip())
    return True


def wirft(fehlertyp, funktion, *args, **kwargs):
    """Prüft, dass funktion(*args) genau diesen Fehlertyp wirft."""
    try:
        funktion(*args, **kwargs)
    except NotImplementedError:
        raise
    except fehlertyp:
        return True
    except Exception as e:
        raise AssertionError(f"erwartet {fehlertyp.__name__}, erhalten {type(e).__name__}: {e}")
    raise AssertionError(f"erwartet {fehlertyp.__name__}, aber es wurde kein Fehler geworfen")


def vorhersage(deine, wahr):
    """Vergleicht deine Vorhersage mit dem echten Verhalten."""
    if deine is None or deine is ...:
        raise NotImplementedError("Vorhersage fehlt")
    if not _gleich(deine, wahr):
        raise AssertionError(f"Vorhersage {deine!r} stimmt nicht – tatsächlich: {wahr!r}. Warum?")
    return True


def pruefe(thema, nr, checks):
    """Führt alle Checks einer Aufgabe aus. Wirft nie – Run All bricht nicht ab."""
    bestanden, meldungen, offen = 0, [], False
    for text, check in checks:
        try:
            if not bool(check()):
                raise AssertionError("Bedingung nicht erfüllt")
            bestanden += 1
        except NotImplementedError as e:
            offen = True
            meldungen.append(f"⏳ {text}: {e or 'noch nicht implementiert'}")
        except NameError as e:
            meldungen.append(f"❌ {text}: {e} – Lösungszelle ausgeführt?")
        except Exception as e:
            meldungen.append(f"❌ {text}: {type(e).__name__}: {e}")
        finally:
            if plt is not None:
                plt.close("all")
    gesamt = len(checks)
    fertig = bestanden == gesamt
    stufe = 5 if thema == "MOCK" else _STUFE_VON_NR[nr]
    _FORTSCHRITT[(thema, nr)] = dict(stufe=stufe, bestanden=bestanden, gesamt=gesamt, fertig=fertig)
    if fertig:
        print(f"✅ {thema} Aufgabe {nr}: alle {gesamt} Tests bestanden.")
    elif offen and bestanden == 0:
        print(f"⏳ {thema} Aufgabe {nr}: noch offen (0/{gesamt}).")
    else:
        print(f"❌ {thema} Aufgabe {nr}: {bestanden}/{gesamt} Tests bestanden.")
    for m in meldungen:
        print("   ", m)


def zeige_fortschritt(nur_thema=None):
    """Fortschritt pro Thema. Bestandene Tests ≠ bewiesenes Verständnis!"""
    zeilen = []
    for thema, name in THEMEN.items():
        if nur_thema and thema != nur_thema:
            continue
        nummern = sorted(n for (t, n) in _ANZAHL_TESTS if t == thema)
        if not nummern:
            continue
        fertig = [n for n in nummern if _FORTSCHRITT.get((thema, n), {}).get("fertig")]
        tests_ok = sum(_FORTSCHRITT.get((thema, n), {}).get("bestanden", 0) for n in nummern)
        tests_ges = sum(_ANZAHL_TESTS[(thema, n)] for n in nummern)
        if thema == "MOCK":
            stufen_ok = "–"
        else:
            stufen_ok = ", ".join(
                f"{s} {STUFEN[s]}" for s in STUFEN
                if all(n in fertig for n in nummern if _STUFE_VON_NR[n] == s)
            ) or "–"
        zeilen.append({
            "Thema": name,
            "Aufgaben fertig": f"{len(fertig)}/{len(nummern)}",
            "Tests bestanden": f"{tests_ok}/{tests_ges}",
            "Fortschritt": f"{100 * len(fertig) / len(nummern):.0f} %",
            "Stufen komplett": stufen_ok,
        })
    print("Hinweis: Grüne Tests zeigen, dass dein Code funktioniert – nicht, dass du ihn "
          "ohne Rechner auf Papier vorhersagen könntest. Prüfe das mit den Teach-Back-Fragen.")
    breite = max(len(z["Thema"]) for z in zeilen) if zeilen else 5
    for z in zeilen:
        print(f"{z['Thema']:<{breite}}  {z['Aufgaben fertig']:>6} Aufgaben  {z['Tests bestanden']:>7} Tests  {z['Fortschritt']:>5}  Stufen: {z['Stufen komplett']}")
    return zeilen


print("Setup fertig. Prüfwerkzeuge geladen.")
'''


def _md(text: str) -> str:
    return textwrap.dedent(text).strip()


def aufgabe_zellen(a: Aufgabe, mit_hinweisen: bool = True):
    stufe = STUFE_VON_NR[a.nr] if a.thema != "MOCK" else 5
    stufen_name = {1: "Grundverständnis", 2: "Anwendung", 3: "Konzept & Randfälle",
                   4: "Debugging & Kombination", 5: "Prüfungsniveau", 6: "Transfer"}[stufe]
    kopf = f"### {a.id.replace('-', ' · Aufgabe ')} – {a.titel}\n\n"
    kopf += f"**Stufe {stufe}: {stufen_name}**\n\n" if a.thema != "MOCK" else ""
    md = kopf + f"**Lernziel:** {_md(a.lernziel)}\n\n**Aufgabe:**\n\n{_md(a.aufgabe)}\n\n" \
                f"**Erwartetes Verhalten:**\n\n{_md(a.erwartet)}"
    zellen = [new_markdown_cell(md, metadata={"pruefung": {"id": a.id, "rolle": "aufgabe"}})]
    if mit_hinweisen and a.hinweise:
        labels = ["Hinweis 1 – Denkfrage", "Hinweis 2 – Prinzip", "Hinweis 3 – Struktur"]
        teile = [f"<details><summary>💡 {lab}</summary>\n\n{_md(h)}\n\n</details>"
                 for lab, h in zip(labels, a.hinweise)]
        zellen.append(new_markdown_cell("\n\n".join(teile),
                                        metadata={"pruefung": {"id": a.id, "rolle": "hinweise"}}))
    zellen.append(new_code_cell(textwrap.dedent(a.stub).strip(),
                                metadata={"pruefung": {"id": a.id, "rolle": "student"}}))
    zellen.append(new_code_cell(a.check_code(),
                                metadata={"pruefung": {"id": a.id, "rolle": "pruefung"}}))
    return zellen


DEFAULT_IMPORTS = r'''for _modul, _name in (("numpy", "np"), ("pandas", "pd"), ("matplotlib.pyplot", "plt")):
    try:
        globals()[_name] = __import__(_modul, fromlist=["_"])
    except ImportError:
        globals()[_name] = None'''


def baue_notebook(intro: str, themen: list[tuple[str, str, list[Aufgabe]]],
                  mock_intro: str, mock: list[Aufgabe], schluss: str,
                  themen_namen: dict[str, str], imports: str = DEFAULT_IMPORTS, extra: str = ""):
    alle = [a for _, _, aufg in themen for a in aufg] + mock
    anzahl = {(a.thema, a.nr): a.anzahl_checks() for a in alle}
    namen = dict(themen_namen)
    if mock:
        namen.setdefault("MOCK", "Probeklausur")
    setup = SETUP.replace("__IMPORTS__", textwrap.dedent(imports).strip())
    setup = setup.replace("__THEMEN__", repr(namen))
    setup = setup.replace("__EXTRA__", textwrap.dedent(extra).strip())
    setup = setup.replace("__ANZAHL_TESTS__", "{\n" + "".join(
        f"    ({t!r}, {n}): {c},\n" for (t, n), c in anzahl.items()) + "}")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"},
    }
    nb.cells.append(new_markdown_cell(_md(intro)))
    nb.cells.append(new_code_cell(setup.strip(), metadata={"pruefung": {"rolle": "setup"}}))
    for kuerzel, theorie, aufgaben in themen:
        nb.cells.append(new_markdown_cell(_md(theorie)))
        for a in aufgaben:
            nb.cells.extend(aufgabe_zellen(a))
        nb.cells.append(new_markdown_cell(f"#### Fortschritt {kuerzel}"))
        nb.cells.append(new_code_cell(f'zeige_fortschritt("{kuerzel}")',
                                      metadata={"pruefung": {"rolle": "fortschritt"}}))
    nb.cells.append(new_markdown_cell(_md(mock_intro)))
    for a in mock:
        nb.cells.extend(aufgabe_zellen(a, mit_hinweisen=False))
    nb.cells.append(new_markdown_cell(_md(schluss)))
    nb.cells.append(new_code_cell("zeige_fortschritt()",
                                  metadata={"pruefung": {"rolle": "fortschritt"}}))
    return nb


# ---------------------------------------------------------------- Validierung

def fuehre_aus(nb, ersatz: dict[str, str] | None = None):
    """Führt alle Codezellen in einem Namespace aus. Gibt (namespace, fehler, ausgabe) zurück."""
    ns: dict = {"__name__": "__main__"}
    fehler, puffer = [], io.StringIO()
    for i, zelle in enumerate(nb.cells):
        if zelle.cell_type != "code":
            continue
        meta = zelle.metadata.get("pruefung", {})
        code = zelle.source
        if ersatz is not None and meta.get("rolle") == "student":
            code = ersatz[meta["id"]]
        try:
            with contextlib.redirect_stdout(puffer):
                exec(compile(code, f"<zelle {i} {meta.get('id', meta.get('rolle'))}>", "exec"), ns)
        except Exception as e:  # noqa: BLE001
            fehler.append((i, meta, f"{type(e).__name__}: {e}"))
    return ns, fehler, puffer.getvalue()


def validiere(nb, aufgaben: list[Aufgabe], nb_text: str):
    import warnings
    warnings.simplefilter("ignore")
    berichte = []
    # (c) Struktur
    nbformat.validate(nb)
    for i, z in enumerate(nb.cells):
        if z.cell_type == "code":
            ast.parse(z.source)
    pro_thema: dict[str, int] = {}
    for a in aufgaben:
        pro_thema[a.thema] = pro_thema.get(a.thema, 0) + 1
    for t, n in pro_thema.items():
        assert t == "MOCK" or n == 10, f"{t} hat {n} Aufgaben statt 10"
    for a in aufgaben:
        assert "# REF" in a.ref, f"{a.id}: Referenz ohne # REF-Marker"
        assert textwrap.dedent(a.ref).strip() not in nb_text
        if a.thema != "MOCK":
            assert len(a.hinweise) == 3, f"{a.id}: {len(a.hinweise)} Hinweise"
    assert "# REF" not in nb_text, "Referenzmarker im Notebook gefunden!"
    berichte.append(f"Struktur ok: {pro_thema}, Codezellen parsen, nbformat valide, keine Referenzen.")

    # (a) wie ausgeliefert: kein ungefangener Fehler, keine Aufgabe fertig
    ns, fehler, out = fuehre_aus(nb)
    assert not fehler, f"Lauf (a) – ungefangene Fehler: {fehler}"
    fp = ns["_FORTSCHRITT"]
    assert len(fp) == len(aufgaben), f"(a) nur {len(fp)} Prüfzellen gelaufen"
    fertig_a = [k for k, v in fp.items() if v["fertig"]]
    assert not fertig_a, f"(a) schon ohne Lösung bestanden: {fertig_a}"
    berichte.append(f"Lauf (a) Stubs: {len(fp)} Prüfzellen, 0 fertig, 0 ungefangene Fehler.")

    # (b) Referenzen eingesetzt: alles grün
    ersatz = {a.id: textwrap.dedent(a.ref).strip() for a in aufgaben}
    ns, fehler, out = fuehre_aus(nb, ersatz)
    assert not fehler, f"Lauf (b) – ungefangene Fehler: {fehler}"
    fp = ns["_FORTSCHRITT"]
    rot = {k: v for k, v in fp.items() if not v["fertig"]}
    if rot:
        relevante = [z for z in out.splitlines() if z.startswith(("❌", "   ", "⏳"))]
        raise AssertionError(f"(b) Referenz besteht nicht: {rot}\n" + "\n".join(relevante))
    with contextlib.redirect_stdout(io.StringIO()):
        ns["zeige_fortschritt"]()
    berichte.append(f"Lauf (b) Referenzen: {len(fp)}/{len(aufgaben)} fertig.")

    # (d) jede Aufgabe einzeln: nur Setup + eigene Lösung + eigene Prüfzelle
    setup = next(z.source for z in nb.cells if z.metadata.get("pruefung", {}).get("rolle") == "setup")
    pruef = {z.metadata["pruefung"]["id"]: z.source for z in nb.cells
             if z.metadata.get("pruefung", {}).get("rolle") == "pruefung"}
    einzeln_rot = []
    for a in aufgaben:
        ns = {"__name__": "__main__"}
        with contextlib.redirect_stdout(io.StringIO()):
            for code in (setup, ersatz[a.id], pruef[a.id]):
                exec(code, ns)
        if not ns["_FORTSCHRITT"][(a.thema, a.nr)]["fertig"]:
            einzeln_rot.append(a.id)
    assert not einzeln_rot, f"(d) nicht einzeln lauffähig: {einzeln_rot}"
    berichte.append(f"Lauf (d) einzeln: {len(aufgaben)}/{len(aufgaben)} unabhängig lauffähig.")
    return berichte


def schreibe(nb, pfad: str) -> str:
    text = nbformat.writes(nb)
    json.loads(text)
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(text)
    return text
