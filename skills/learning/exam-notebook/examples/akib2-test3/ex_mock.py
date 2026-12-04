from core import Aufgabe

A = []

A.append(Aufgabe(
    "MOCK", 1, "Einträge pro Kalenderwoche",
    "pandas + datetime: Text in Daten umwandeln und nach ISO-Kalenderwoche zählen.",
    "Schreibe `eintraege_pro_kw(df)`. `df` hat eine Spalte `\"datum\"` mit Texten im Format `TT.MM.JJJJ`. Gib eine **Series** zurück: Index = ISO-Kalenderwoche (Montag bis Sonntag) als Zahl, Wert = Anzahl der Einträge, sortiert nach Kalenderwoche. `df` bleibt unverändert.",
    "`[\"30.11.2026\", \"01.12.2026\", \"07.12.2026\"]` → `{49: 2, 50: 1}`. Achtung beim Jahreswechsel!",
    r'''
def eintraege_pro_kw(df: pd.DataFrame) -> pd.Series:
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Zählung pro KW", lambda: erwarte(eintraege_pro_kw(_termine()), pd.Series({49: 3, 50: 2, 51: 1, 53: 2}))),
("Jahreswechsel: 01.01.2027 liegt in KW 53", lambda: erwarte(int(eintraege_pro_kw(_termine()).loc[53]), 2)),
("sortiert", lambda: eintraege_pro_kw(_termine()).index.is_monotonic_increasing),
("df unverändert", lambda: erwarte(_termine_nach_aufruf(), _termine())),
''',
    r'''
def eintraege_pro_kw(df):  # REF
    daten = pd.to_datetime(df["datum"], format="%d.%m.%Y")
    return daten.dt.isocalendar().week.value_counts().sort_index()
''',
    vor=r'''
def _termine():
    return pd.DataFrame({"datum": ["30.11.2026", "01.12.2026", "06.12.2026", "07.12.2026",
                                   "08.12.2026", "14.12.2026", "31.12.2026", "01.01.2027"]})


def _termine_nach_aufruf():
    df = _termine()
    eintraege_pro_kw(df)
    return df
''',
))

A.append(Aufgabe(
    "MOCK", 2, "Würfelstatistik mit NumPy",
    "NumPy-Zufallsgenerator mit Seed und vektorisiertes Zählen.",
    "Schreibe `wuerfel_haeufigkeiten(n, seed)`. Simuliere `n` Würfe eines sechsseitigen Würfels mit `np.random.default_rng(seed)` und gib ein Array der Länge 6 mit den **relativen Häufigkeiten** der Augenzahlen 1 bis 6 zurück (Index 0 = Augenzahl 1). Bei `n <= 0` soll ein `ValueError` entstehen.",
    "`wuerfel_haeufigkeiten(60000, 1)` → sechs Werte, jeweils ≈ 0.167, Summe 1.0",
    r'''
def wuerfel_haeufigkeiten(n: int, seed: int) -> np.ndarray:
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Länge 6", lambda: erwarte(wuerfel_haeufigkeiten(100, 0).shape, (6,))),
("Summe 1.0", lambda: erwarte(float(wuerfel_haeufigkeiten(100, 0).sum()), 1.0)),
("≈ gleichverteilt", lambda: bool(np.all(np.abs(wuerfel_haeufigkeiten(60000, 1) - 1 / 6) < 0.01))),
("reproduzierbar", lambda: erwarte(wuerfel_haeufigkeiten(50, 7), wuerfel_haeufigkeiten(50, 7))),
("Augenzahl 6 wird gezählt", lambda: wuerfel_haeufigkeiten(600, 2)[5] > 0),
("n = 0 → ValueError", lambda: wirft(ValueError, wuerfel_haeufigkeiten, 0, 1)),
''',
    r'''
def wuerfel_haeufigkeiten(n, seed):  # REF
    if n <= 0:
        raise ValueError("n muss > 0 sein")
    wuerfe = np.random.default_rng(seed).integers(1, 7, size=n)
    return np.bincount(wuerfe, minlength=7)[1:] / n
''',
))

A.append(Aufgabe(
    "MOCK", 3, "Alle CSV-Dateien eines Ordners",
    "os + pandas: Dateien finden, einlesen und mit Herkunftsangabe zusammenführen.",
    "Schreibe `lade_alle_csv(ordner)`. Lies alle Dateien mit der Endung `.csv` im `ordner` ein, **alphabetisch nach Dateiname**, und hänge sie untereinander. Ergänze die Spalte `\"quelle\"` mit dem Dateinamen. Der Index läuft neu `0, 1, …`. Ohne CSV-Dateien ist das Ergebnis ein **leerer** DataFrame.",
    "`a.csv` (2 Zeilen) + `b.csv` (1 Zeile) + `notiz.txt` → 3 Zeilen, `quelle = [a.csv, a.csv, b.csv]`",
    r'''
def lade_alle_csv(ordner: str) -> pd.DataFrame:
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Werte in Dateireihenfolge", lambda: _csv_ordner(lambda d: erwarte(lade_alle_csv(d)["x"].tolist(), [1, 3, 5]))),
("Spalte quelle", lambda: _csv_ordner(lambda d: erwarte(lade_alle_csv(d)["quelle"].tolist(), ["a.csv", "a.csv", "b.csv"]))),
("Spalten", lambda: _csv_ordner(lambda d: erwarte(list(lade_alle_csv(d).columns), ["x", "y", "quelle"]))),
("Index 0..2", lambda: _csv_ordner(lambda d: erwarte(list(lade_alle_csv(d).index), [0, 1, 2]))),
("ohne CSV → leer", lambda: _leerer_ordner()),
''',
    r'''
def lade_alle_csv(ordner):  # REF
    teile = []
    for name in sorted(os.listdir(ordner)):
        if name.endswith(".csv"):
            teil = pd.read_csv(os.path.join(ordner, name))
            teil["quelle"] = name
            teile.append(teil)
    if not teile:
        return pd.DataFrame()
    return pd.concat(teile, ignore_index=True)
''',
    vor=r'''
def _csv_ordner(pruef):
    with tempfile.TemporaryDirectory() as d:
        for name, inhalt in {"b.csv": "x,y\n5,6\n", "a.csv": "x,y\n1,2\n3,4\n", "notiz.txt": "x,y\n9,9\n"}.items():
            with open(os.path.join(d, name), "w") as f:
                f.write(inhalt)
        return pruef(d)


def _leerer_ordner():
    with tempfile.TemporaryDirectory() as d:
        return erwarte(len(lade_alle_csv(d)), 0)
''',
))

A.append(Aufgabe(
    "MOCK", 4, "Funktionsgraph zeichnen",
    "NumPy + Matplotlib: Stützstellen erzeugen, vektorisiert auswerten, beschriften, Eingaben prüfen.",
    "Schreibe `plot_funktion(f, start, ende, n)`. Die Funktion zeichnet `f` auf `n` gleichmäßig verteilten Punkten von `start` bis **einschließlich** `ende` als Linie. Beschriftungen: x-Achse `\"x\"`, y-Achse `\"f(x)\"`, Titel = Name der Funktion (`f.__name__`). Gib `(fig, ax)` zurück. Bei `n < 2` oder `start >= ende` soll ein `ValueError` entstehen. `f` wird mit einem ganzen NumPy-Array aufgerufen.",
    "`plot_funktion(np.sin, 0, np.pi, 50)` → Linie mit 50 Punkten, Titel `\"sin\"`",
    r'''
def plot_funktion(f, start: float, ende: float, n: int):
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("x-Werte inkl. Ende", lambda: erwarte(np.asarray(plot_funktion(np.sin, 0, np.pi, 50)[1].lines[0].get_xdata()), np.linspace(0, np.pi, 50))),
("y-Werte = f(x)", lambda: erwarte(np.asarray(plot_funktion(np.square, -1, 1, 5)[1].lines[0].get_ydata()), np.array([1.0, 0.25, 0.0, 0.25, 1.0]))),
("Titel = Funktionsname", lambda: erwarte(plot_funktion(np.sin, 0, 1, 10)[1].get_title(), "sin")),
("Beschriftungen", lambda: erwarte((plot_funktion(np.sin, 0, 1, 10)[1].get_xlabel(), plot_funktion(np.sin, 0, 1, 10)[1].get_ylabel()), ("x", "f(x)"))),
("n < 2 → ValueError", lambda: wirft(ValueError, plot_funktion, np.sin, 0, 1, 1)),
("start >= ende → ValueError", lambda: wirft(ValueError, plot_funktion, np.sin, 2, 1, 10)),
''',
    r'''
def plot_funktion(f, start, ende, n):  # REF
    if n < 2 or start >= ende:
        raise ValueError("ungültige Eingabe")
    x = np.linspace(start, ende, n)
    fig, ax = plt.subplots()
    ax.plot(x, f(x))
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f.__name__)
    return fig, ax
''',
))

A.append(Aufgabe(
    "MOCK", 5, "Kreuztabelle der Durchschnittsnoten",
    "pandas: Pivot-Tabellen erstellen und mit fehlenden Kombinationen umgehen.",
    "Schreibe `pivot_noten(df)` für einen DataFrame wie `beispiel_noten()`. Gib eine Tabelle zurück: Zeilen = `studiengang` (Indexname `\"studiengang\"`), Spalten = `modul` (Spaltenname `\"modul\"`), Werte = Durchschnittsnote, auf 2 Nachkommastellen gerundet. Kombinationen ohne Daten bleiben `NaN`.",
    "`pivot_noten(beispiel_noten())` →\n```\nmodul        Mathe  Prog\nstudiengang\nAKI            2.0  2.15\nSEB            2.0  3.70\nWIN            3.5  2.85\n```",
    r'''
def pivot_noten(df: pd.DataFrame) -> pd.DataFrame:
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Kreuztabelle", lambda: erwarte(pivot_noten(beispiel_noten()), _erwartete_pivot())),
("fehlende Kombination → NaN", lambda: bool(np.isnan(pivot_noten(beispiel_noten().query("name != 'Jon'")).loc["SEB", "Prog"]))),
("df unverändert", lambda: _pivot_df_unveraendert()),
''',
    r'''
def pivot_noten(df):  # REF
    return df.pivot_table(index="studiengang", columns="modul", values="note", aggfunc="mean").round(2)
''',
    vor=r'''
def _erwartete_pivot():
    erwartet = pd.DataFrame({"Mathe": [2.0, 2.0, 3.5], "Prog": [2.15, 3.7, 2.85]},
                            index=pd.Index(["AKI", "SEB", "WIN"], name="studiengang"))
    erwartet.columns.name = "modul"
    return erwartet


def _pivot_df_unveraendert():
    df = beispiel_noten()
    pivot_noten(df)
    return erwarte(df, beispiel_noten())
''',
))
