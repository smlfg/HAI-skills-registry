from core import Aufgabe

THEORIE = r'''
---
## Thema 3 – Data Handling mit Pandas

**Kurz und knapp (Sitzung 6, Intermediate Python 4):**

- `DataFrame` = Tabelle, `Series` = eine Spalte mit Index. `df["a"]` liefert eine Series, `df[["a"]]` einen DataFrame.
- Überblick: `df.shape`, `df.columns`, `df.head()`, `df.info()`, `df.describe()`.
- Filtern mit Masken: `df[df["note"] <= 2.0]`. Verknüpfen mit `&` und `|`, jede Bedingung in Klammern.
- `df.loc[zeilen_label, spalten]` arbeitet mit **Labels**, das Slice-Ende ist **inklusive**. `df.iloc[pos]` arbeitet mit **Positionen**, das Ende ist exklusiv.
- `groupby("spalte")["wert"].mean()`, `.size()`, `.agg(...)`; `sort_values`, `reset_index`.
- Fehlende Werte: `isna`, `dropna(subset=…)`, `fillna`. Pandas-Methoden wie `mean` überspringen `NaN` standardmäßig.
- Einlesen: `pd.read_csv(datei, sep=";", decimal=",")` für deutsche CSV-Dateien.
- Verbinden: `merge(…, on=…, how="inner" | "left")`.
- **pandas 3: Copy-on-Write.** `df[maske]["spalte"] = x` (*chained assignment*) ändert **nichts**. Richtig ist `df.loc[maske, "spalte"] = x`.

`beispiel_noten()` (aus der Setup-Zelle) liefert bei jedem Aufruf eine frische Beispieltabelle:
'''

A = []

A.append(Aufgabe(
    "T3", 1, "Einen DataFrame bauen",
    "Einen DataFrame aus Listen erzeugen und seine Struktur verstehen.",
    "Schreibe `erstelle_df(namen, alter)`. Die Funktion gibt einen DataFrame mit den Spalten `\"name\"` und `\"alter\"` (in dieser Reihenfolge) zurück. Sind die Listen unterschiedlich lang, soll ein `ValueError` entstehen.",
    "`erstelle_df([\"Ada\", \"Bo\"], [20, 21])` →\n```\n  name  alter\n0  Ada     20\n1   Bo     21\n```",
    r'''
def erstelle_df(namen: list, alter: list) -> pd.DataFrame:
    """DataFrame mit den Spalten name und alter."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Inhalt", lambda: erwarte(erstelle_df(["Ada", "Bo"], [20, 21]), pd.DataFrame({"name": ["Ada", "Bo"], "alter": [20, 21]}))),
("Spaltenreihenfolge", lambda: erwarte(list(erstelle_df(["X"], [1]).columns), ["name", "alter"])),
("Index 0..n-1", lambda: erwarte(list(erstelle_df(["A", "B", "C"], [1, 2, 3]).index), [0, 1, 2])),
("leere Listen → 0 Zeilen", lambda: erwarte(len(erstelle_df([], [])), 0)),
("ungleich lang → ValueError", lambda: wirft(ValueError, erstelle_df, ["A", "B"], [1])),
''',
    r'''
def erstelle_df(namen, alter):  # REF
    return pd.DataFrame({"name": namen, "alter": alter})
''',
    [
        "Welche Python-Datenstruktur verbindet einen Spaltennamen mit einer Liste von Werten?",
        "`pd.DataFrame` akzeptiert ein Dict *Spaltenname → Werte*. Die Reihenfolge der Schlüssel bestimmt die Spaltenreihenfolge, und gleich lange Spalten sind Pflicht. Pandas prüft das selbst.",
        "Ein einziger Konstruktoraufruf mit einem Dict aus zwei Einträgen.",
    ],
))

A.append(Aufgabe(
    "T3", 2, "Kennzahlen einer Tabelle",
    "`shape` und `columns` lesen und Series von DataFrame unterscheiden.",
    "Schreibe `kennzahlen(df)`. Die Funktion gibt das Tupel `(anzahl_zeilen, anzahl_spalten, spaltennamen_als_liste)` zurück.\n\nSag außerdem voraus: Welchen **Typnamen** hat `beispiel_noten()[[\"note\"]]`? Achte auf die doppelten Klammern.",
    "`kennzahlen(beispiel_noten())` → `(12, 5, ['name', 'studiengang', 'modul', 'semester', 'note'])`",
    r'''
def kennzahlen(df: pd.DataFrame) -> tuple:
    """(Zeilen, Spalten, Liste der Spaltennamen)."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_typ = None  # TODO: "Series" oder "DataFrame"?
''',
    r'''
("Beispieldaten", lambda: erwarte(kennzahlen(beispiel_noten()), (12, 5, ["name", "studiengang", "modul", "semester", "note"]))),
("Spaltennamen als list", lambda: erwarte(type(kennzahlen(beispiel_noten())[2]), list)),
("leerer DataFrame", lambda: erwarte(kennzahlen(pd.DataFrame({"a": []})), (0, 1, ["a"]))),
("Vorhersage df[[...]]", lambda: vorhersage(vorhersage_typ, type(beispiel_noten()[["note"]]).__name__)),
''',
    r'''
def kennzahlen(df):  # REF
    zeilen, spalten = df.shape
    return zeilen, spalten, list(df.columns)


vorhersage_typ = "DataFrame"
''',
    [
        "Welches Attribut eines DataFrames liefert beide Größen auf einmal? Welchen Typ hat `df.columns`?",
        "`df.shape` ist ein Tupel `(zeilen, spalten)`. `df.columns` ist ein `Index`-Objekt, keine Liste, und lässt sich umwandeln.",
        "Tupel entpacken und die Spaltennamen in eine Liste umwandeln.",
    ],
))

A.append(Aufgabe(
    "T3", 3, "Gute Noten filtern",
    "Zeilen per boolescher Maske filtern und den Index neu aufbauen.",
    "Schreibe `gute_noten(df, grenze)`. Die Funktion gibt alle Zeilen mit `note <= grenze` zurück (alle Spalten), mit **neuem Index** `0, 1, 2, …`. `df` selbst bleibt unverändert.",
    "`gute_noten(beispiel_noten(), 1.7)[\"name\"].tolist()` → `['Anna', 'Emil', 'Hanna', 'Kai']`",
    r'''
def gute_noten(df: pd.DataFrame, grenze: float) -> pd.DataFrame:
    """Zeilen mit note <= grenze, Index neu ab 0."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("richtige Namen", lambda: erwarte(gute_noten(beispiel_noten(), 1.7)["name"].tolist(), ["Anna", "Emil", "Hanna", "Kai"])),
("neuer Index 0..3", lambda: erwarte(list(gute_noten(beispiel_noten(), 1.7).index), [0, 1, 2, 3])),
("alle Spalten erhalten", lambda: erwarte(list(gute_noten(beispiel_noten(), 2.0).columns), list(beispiel_noten().columns))),
("Grenze inklusive", lambda: erwarte(len(gute_noten(beispiel_noten(), 1.0)), 1)),
("kein Treffer → leer", lambda: erwarte(len(gute_noten(beispiel_noten(), 0.5)), 0)),
("Original unverändert", lambda: _df_unveraendert(lambda df: gute_noten(df, 2.0))),
''',
    r'''
def gute_noten(df, grenze):  # REF
    return df[df["note"] <= grenze].reset_index(drop=True)
''',
    [
        "Was ergibt `df[\"note\"] <= 1.7`, ein DataFrame oder etwas anderes? Welche Index-Werte behalten die gefilterten Zeilen?",
        "Eine Bedingung auf eine Spalte liefert eine **boolesche Series**. `df[maske]` behält die **alten** Index-Labels. Neu nummerieren kannst du mit `reset_index`. Was macht dessen Parameter `drop`?",
        "Maske bilden → Zeilen auswählen → Index zurücksetzen, ohne den alten Index als Spalte zu behalten.",
    ],
    vor=r'''
def _df_unveraendert(funktion):
    df = beispiel_noten()
    funktion(df)
    return erwarte(df, beispiel_noten(), "Original verändert –")
''',
))

A.append(Aufgabe(
    "T3", 4, "Durchschnitt pro Studiengang",
    "Mit `groupby` aggregieren.",
    "Schreibe `mittel_pro_studiengang(df)`. Die Funktion gibt eine **Series** zurück: Index = Studiengang (alphabetisch), Wert = durchschnittliche Note.",
    "`mittel_pro_studiengang(beispiel_noten())` →\n```\nAKI    2.060000\nSEB    2.566667\nWIN    3.175000\n```",
    r'''
def mittel_pro_studiengang(df: pd.DataFrame) -> pd.Series:
    """Durchschnittsnote je Studiengang (Series, Index alphabetisch)."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Werte", lambda: erwarte(mittel_pro_studiengang(beispiel_noten()), pd.Series({"AKI": 10.3 / 5, "SEB": 7.7 / 3, "WIN": 12.7 / 4}))),
("Rückgabe ist Series", lambda: isinstance(mittel_pro_studiengang(beispiel_noten()), pd.Series)),
("Index alphabetisch", lambda: erwarte(list(mittel_pro_studiengang(beispiel_noten()).index), ["AKI", "SEB", "WIN"])),
("nur eine Gruppe", lambda: erwarte(mittel_pro_studiengang(beispiel_noten().iloc[:2]).tolist(), [2.0])),
''',
    r'''
def mittel_pro_studiengang(df):  # REF
    return df.groupby("studiengang")["note"].mean()
''',
    [
        "Wie würdest du das mit Papier und Stift lösen: Welche Zeilen kommen zusammen, und was rechnest du dann pro Stapel aus?",
        "*Split – Apply – Combine*: `groupby` teilt in Gruppen, eine Spaltenauswahl legt fest, **was** zusammengefasst wird, eine Aggregatfunktion rechnet. Die Gruppen-Schlüssel landen sortiert im Index.",
        "Gruppieren nach der Studiengangsspalte → die Notenspalte auswählen → Aggregation anwenden.",
    ],
))

A.append(Aufgabe(
    "T3", 5, "loc oder iloc?",
    "Label-basiertes und positionsbasiertes Indexieren sicher unterscheiden, auch bei der Slice-Grenze.",
    "Der DataFrame unten hat Matrikelnummern als Index (101–105). Schreibe zwei Funktionen:\n\n- `per_label(df, von, bis)`: Zeilen mit den Index-**Labels** `von` bis **einschließlich** `bis`\n- `per_position(df, von, bis)`: Zeilen an den **Positionen** `von` bis **ausschließlich** `bis`\n\nSag außerdem voraus: Wie viele Zeilen hat `df.loc[102:104]`?",
    "`df = pd.DataFrame({\"name\": list(\"ABCDE\")}, index=[101, 102, 103, 104, 105])`\n\n- `per_label(df, 102, 104)[\"name\"].tolist()` → `['B', 'C', 'D']`\n- `per_position(df, 1, 3)[\"name\"].tolist()` → `['B', 'C']`",
    r'''
def per_label(df: pd.DataFrame, von, bis) -> pd.DataFrame:
    # TODO: deine Lösung
    raise NotImplementedError


def per_position(df: pd.DataFrame, von: int, bis: int) -> pd.DataFrame:
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_loc_laenge = None  # TODO: Zahl
''',
    r'''
("per_label inklusive", lambda: erwarte(per_label(_matrikel(), 102, 104)["name"].tolist(), ["B", "C", "D"])),
("per_position exklusiv", lambda: erwarte(per_position(_matrikel(), 1, 3)["name"].tolist(), ["B", "C"])),
("per_label behält Labels", lambda: erwarte(list(per_label(_matrikel(), 101, 101).index), [101])),
("per_position ab 0", lambda: erwarte(per_position(_matrikel(), 0, 1)["name"].tolist(), ["A"])),
("Label ≠ Position", lambda: erwarte(per_label(_matrikel(), 103, 105)["name"].tolist(), ["C", "D", "E"])),
("Vorhersage", lambda: vorhersage(vorhersage_loc_laenge, len(_matrikel().loc[102:104]))),
''',
    r'''
def per_label(df, von, bis):  # REF
    return df.loc[von:bis]


def per_position(df, von, bis):
    return df.iloc[von:bis]


vorhersage_loc_laenge = 3
''',
    [
        "Gibt es in diesem DataFrame eine Zeile mit dem Label `0`? Gibt es eine Zeile an Position `0`?",
        "`loc` fragt „**wie heißt** die Zeile?“, `iloc` fragt „**an welcher Stelle** steht sie?“. Bei `loc`-Slices ist das Ende enthalten, weil es bei Labels keinen natürlichen Nachfolger gibt.",
        "Jede Funktion ist ein einzelner Slice, einmal mit `loc` und einmal mit `iloc`.",
    ],
    vor=r'''
def _matrikel():
    return pd.DataFrame({"name": list("ABCDE")}, index=[101, 102, 103, 104, 105])
''',
))

A.append(Aufgabe(
    "T3", 6, "Fehlende Werte bereinigen",
    "Mit `NaN` umgehen: Zeilen gezielt entfernen, Lücken sinnvoll auffüllen, Reihenfolge beachten.",
    "Schreibe `bereinige(df)` für einen DataFrame mit den Spalten `name` und `note`:\n\n1. Entferne Zeilen ohne `name`.\n2. Fülle fehlende `note`-Werte mit dem **Median** der Noten, die **nach Schritt 1** übrig sind.\n3. Gib einen **neuen** DataFrame mit Index `0, 1, …` zurück. Das Original bleibt unverändert.\n\nSag außerdem voraus: Was ergibt `pd.Series([1.0, np.nan, 3.0]).mean()`?",
    "`name = [\"A\", None, \"C\", \"D\", \"E\"]`, `note = [1.0, 5.0, NaN, 2.0, 3.0]` → Namen `A, C, D, E`, Noten `1.0, 2.0, 2.0, 3.0`",
    r'''
def bereinige(df: pd.DataFrame) -> pd.DataFrame:
    """Zeilen ohne Namen entfernen, fehlende Noten mit dem Median füllen."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_mean = None  # TODO: Zahl (oder nan?)
''',
    r'''
("Namen", lambda: erwarte(bereinige(_roh())["name"].tolist(), ["A", "C", "D", "E"])),
("Median nach dem Entfernen", lambda: erwarte(bereinige(_roh())["note"].tolist(), [1.0, 2.0, 2.0, 3.0])),
("keine NaN mehr", lambda: erwarte(int(bereinige(_roh()).isna().sum().sum()), 0)),
("Index 0..3", lambda: erwarte(list(bereinige(_roh()).index), [0, 1, 2, 3])),
("Original unverändert", lambda: _roh_unveraendert()),
("Vorhersage mean mit NaN", lambda: vorhersage(vorhersage_mean, pd.Series([1.0, np.nan, 3.0]).mean())),
''',
    r'''
def bereinige(df):  # REF
    ergebnis = df.dropna(subset=["name"]).copy()
    ergebnis["note"] = ergebnis["note"].fillna(ergebnis["note"].median())
    return ergebnis.reset_index(drop=True)


vorhersage_mean = 2.0
''',
    [
        "Würde sich der Median ändern, wenn du **zuerst** auffüllst und **dann** Zeilen entfernst? Rechne es für das Beispiel aus.",
        "`dropna(subset=[…])` entfernt nur Zeilen mit Lücken in **bestimmten** Spalten. Pandas-Statistiken wie `median` ignorieren `NaN` automatisch, anders als NumPy ohne `nan`-Präfix.",
        "Erst entfernen (Ergebnis in neuer Variable), dann den Median **dieser** Notenspalte berechnen und damit auffüllen, zum Schluss den Index zurücksetzen.",
    ],
    vor=r'''
def _roh():
    return pd.DataFrame({"name": ["A", None, "C", "D", "E"], "note": [1.0, 5.0, np.nan, 2.0, 3.0]})


def _roh_unveraendert():
    df = _roh()
    bereinige(df)
    return erwarte(df, _roh(), "Original verändert –")
''',
))

A.append(Aufgabe(
    "T3", 7, "Debugging: Chained Assignment",
    "Verstehen, warum Chained Assignment unter Copy-on-Write (pandas 3) wirkungslos ist, und `loc` richtig einsetzen.",
    "Alle Noten **über 4.0** sollen auf `5.0` gesetzt werden. Die Funktion soll einen **neuen** DataFrame zurückgeben und das Original unverändert lassen. Die Version unten funktioniert nicht.\n\n1. Sag voraus, welche Notenliste `df[\"note\"].tolist()` nach dem Aufruf der **fehlerhaften** Version enthält, für `df` mit den Noten `[4.3, 2.0, 4.7]`.\n2. Repariere die Funktion.",
    "Noten `[4.3, 2.0, 4.7]` → Ergebnis `[5.0, 2.0, 5.0]`, Original bleibt `[4.3, 2.0, 4.7]`",
    r'''
def setze_nicht_bestanden(df: pd.DataFrame) -> pd.DataFrame:
    """Noten > 4.0 → 5.0 in einem neuen DataFrame."""
    # TODO: Diese Version ist fehlerhaft. Repariere sie.
    df[df["note"] > 4.0]["note"] = 5.0
    return df


vorhersage_chained = None  # TODO: Liste der Noten nach der FEHLERHAFTEN Version
''',
    r'''
("Noten > 4.0 werden 5.0", lambda: erwarte(setze_nicht_bestanden(_klausur())["note"].tolist(), [5.0, 2.0, 5.0])),
("Grenze 4.0 bleibt 4.0", lambda: erwarte(setze_nicht_bestanden(pd.DataFrame({"name": ["X"], "note": [4.0]}))["note"].tolist(), [4.0])),
("andere Spalten erhalten", lambda: erwarte(setze_nicht_bestanden(_klausur())["name"].tolist(), ["A", "B", "C"])),
("Original unverändert", lambda: _klausur_unveraendert()),
("Vorhersage", lambda: vorhersage(vorhersage_chained, _wahrheit_chained())),
''',
    r'''
def setze_nicht_bestanden(df):  # REF
    ergebnis = df.copy()
    ergebnis.loc[ergebnis["note"] > 4.0, "note"] = 5.0
    return ergebnis


vorhersage_chained = [4.3, 2.0, 4.7]
''',
    [
        "`df[maske]` erzeugt ein Zwischenergebnis. Schreibt `[\"note\"] = 5.0` dann in **dieses Zwischenergebnis** oder in `df`?",
        "Seit pandas 3 gilt **Copy-on-Write**: Jede Auswahl verhält sich wie eine Kopie. Zuweisungen müssen deshalb in **einem** Indexierungsschritt erfolgen, mit `df.loc[zeilen, spalte] = wert`.",
        "Erst eine Kopie anlegen (Original schützen), dann **ein** `loc`-Zugriff mit Maske und Spaltenname auf der linken Seite der Zuweisung.",
    ],
    vor=r'''
def _klausur():
    return pd.DataFrame({"name": ["A", "B", "C"], "note": [4.3, 2.0, 4.7]})


def _klausur_unveraendert():
    df = _klausur()
    setze_nicht_bestanden(df)
    return erwarte(df, _klausur(), "Original verändert –")


def _wahrheit_chained():
    import warnings
    df = _klausur()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        df[df["note"] > 4.0]["note"] = 5.0
    return df["note"].tolist()
''',
))

A.append(Aufgabe(
    "T3", 8, "Die Besten pro Modul",
    "Sortieren und Gruppieren kombinieren, mit eindeutiger Reihenfolge bei Gleichstand.",
    "Schreibe `top_n_pro_modul(df, n)`. Die Funktion gibt pro Modul die `n` Personen mit den **besten** (niedrigsten) Noten zurück. Bei gleicher Note entscheidet der Name alphabetisch. Ergebnis: Spalten `[\"modul\", \"name\", \"note\"]`, sortiert nach Modul, dann Note, dann Name, Index `0, 1, …`.",
    "`top_n_pro_modul(beispiel_noten(), 3)` →\n```\n   modul   name  note\n0  Mathe   Anna   1.3\n1  Mathe    Kai   1.7\n2  Mathe   Dana   2.0\n3   Prog   Emil   1.0\n4   Prog  Hanna   1.7\n5   Prog  Fatma   3.3\n```",
    r'''
def top_n_pro_modul(df: pd.DataFrame, n: int) -> pd.DataFrame:
    """Die n besten Noten je Modul (Gleichstand: Name alphabetisch)."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("n = 3", lambda: erwarte(top_n_pro_modul(beispiel_noten(), 3), pd.DataFrame({"modul": ["Mathe"] * 3 + ["Prog"] * 3, "name": ["Anna", "Kai", "Dana", "Emil", "Hanna", "Fatma"], "note": [1.3, 1.7, 2.0, 1.0, 1.7, 3.3]}))),
("Gleichstand Dana/Lea → Dana", lambda: "Lea" not in top_n_pro_modul(beispiel_noten(), 3)["name"].tolist()),
("n = 1", lambda: erwarte(top_n_pro_modul(beispiel_noten(), 1)["name"].tolist(), ["Anna", "Emil"])),
("n größer als Gruppe → alle", lambda: erwarte(len(top_n_pro_modul(beispiel_noten(), 10)), 12)),
("Original unverändert", lambda: _df_unveraendert_8()),
''',
    r'''
def top_n_pro_modul(df, n):  # REF
    sortiert = df.sort_values(["modul", "note", "name"])
    return sortiert.groupby("modul").head(n)[["modul", "name", "note"]].reset_index(drop=True)
''',
    [
        "Wenn die Tabelle schon richtig sortiert wäre: Wie würdest du dann pro Modul die ersten `n` Zeilen nehmen?",
        "`sort_values` kann nach **mehreren** Spalten sortieren, die Liste legt die Priorität fest. Gruppen-Objekte haben neben Aggregationen auch Methoden, die **Zeilen** zurückgeben (z. B. die ersten n pro Gruppe).",
        "Sortieren (drei Kriterien) → gruppieren → pro Gruppe die ersten n Zeilen → Spalten auswählen → Index zurücksetzen.",
    ],
    vor=r'''
def _df_unveraendert_8():
    df = beispiel_noten()
    top_n_pro_modul(df, 2)
    return erwarte(df, beispiel_noten(), "Original verändert –")
''',
))

A.append(Aufgabe(
    "T3", 9, "CSV-Auswertung (Prüfungsniveau)",
    "Deutsche CSV-Dateien korrekt einlesen und mehrere Kennzahlen pro Gruppe berechnen.",
    "Schreibe `auswertung(csv_text)`. Der Text ist eine CSV-Datei im **deutschen Format** (Trennzeichen `;`, Dezimalkomma) mit den Spalten `name;modul;note`. Lies sie mit `io.StringIO`. Gib einen DataFrame mit den Spalten `[\"modul\", \"anzahl\", \"mittel\", \"quote_bestanden\"]` zurück:\n\n- `mittel` = Durchschnitt, auf 2 Nachkommastellen gerundet\n- `quote_bestanden` = Anteil der Noten `<= 4.0`, auf 2 Nachkommastellen gerundet\n- sortiert nach `mittel` aufsteigend, Index `0, 1, …`\n\nSag außerdem voraus: Ist die Spalte `note` vom Typ `float`, wenn man **nur** `sep=\";\"` angibt? (`True`/`False`)",
    "Für die CSV in der Prüfzelle:\n```\n   modul  anzahl  mittel  quote_bestanden\n0   Prog       2     1.5             1.00\n1  Mathe       3     3.0             0.67\n2    BWL       2     4.5             0.50\n```",
    r'''
def auswertung(csv_text: str) -> pd.DataFrame:
    """Kennzahlen pro Modul aus deutscher CSV."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_ist_float = None  # TODO: True oder False
''',
    r'''
("Ergebnistabelle", lambda: erwarte(auswertung(_csv()), pd.DataFrame({"modul": ["Prog", "Mathe", "BWL"], "anzahl": [2, 3, 2], "mittel": [1.5, 3.0, 4.5], "quote_bestanden": [1.0, 0.67, 0.5]}))),
("Spalten in Reihenfolge", lambda: erwarte(list(auswertung(_csv()).columns), ["modul", "anzahl", "mittel", "quote_bestanden"])),
("Dezimalkomma richtig gelesen", lambda: erwarte(float(auswertung(_csv())["mittel"].min()), 1.5)),
("ein Modul", lambda: erwarte(auswertung("name;modul;note\nA;X;2,5\nB;X;3,5\n")["mittel"].tolist(), [3.0])),
("Vorhersage", lambda: vorhersage(vorhersage_ist_float, bool(pd.read_csv(io.StringIO(_csv()), sep=";")["note"].dtype == float))),
''',
    r'''
def auswertung(csv_text):  # REF
    df = pd.read_csv(io.StringIO(csv_text), sep=";", decimal=",")
    gruppen = df.groupby("modul")["note"]
    erg = pd.DataFrame({
        "anzahl": gruppen.size(),
        "mittel": gruppen.mean().round(2),
        "quote_bestanden": gruppen.apply(lambda s: (s <= 4.0).mean()).round(2),
    })
    return erg.sort_values("mittel").reset_index()


vorhersage_ist_float = False
''',
    [
        "Was erkennt Pandas in `\"1,3\"`, wenn es das Komma nicht als Dezimaltrennzeichen kennt? Welche Kennzahlen kannst du direkt aus einem `groupby` holen?",
        "`read_csv` hat Parameter für Trennzeichen **und** Dezimalzeichen. Ein Anteil ist der Mittelwert einer booleschen Series. Mehrere Series mit gleichem Index lassen sich zu einem DataFrame zusammensetzen.",
        "Einlesen (zwei Format-Parameter) → nach Modul gruppieren → drei Kennzahlen als Spalten zusammenführen → sortieren → den Gruppenindex wieder zur Spalte machen.",
    ],
    vor=r'''
def _csv():
    return (
        "name;modul;note\n"
        "Anna;Mathe;1,3\n"
        "Ben;Mathe;2,7\n"
        "Cem;Mathe;5,0\n"
        "Dana;Prog;2,0\n"
        "Emil;Prog;1,0\n"
        "Fatma;BWL;4,0\n"
        "Gus;BWL;5,0\n"
    )
''',
))

A.append(Aufgabe(
    "T3", 10, "Transfer: Umsatz pro Kunde",
    "Mehrere Tabellen mit `merge` verbinden und dabei bewusst zwischen inner und left join wählen.",
    "Ein Schreibwarenladen hat drei Tabellen: `kunden` (`kunde_id`, `name`), `bestellungen` (`kunde_id`, `artikel`, `menge`) und `artikel` (`artikel`, `preis`). Schreibe `umsatz_pro_kunde(kunden, bestellungen, artikel)`. Die Funktion gibt einen DataFrame mit den Spalten `[\"name\", \"umsatz\"]` zurück:\n\n- `umsatz` = Summe aus `menge * preis` über alle Bestellungen des Kunden\n- Artikel **ohne Preis** in der Artikeltabelle werden ignoriert.\n- Kunden **ohne Bestellungen** erscheinen mit `0.0`.\n- sortiert nach Umsatz absteigend, bei Gleichstand nach Name, Index `0, 1, …`",
    "Mit den Daten der Prüfzelle → `name: [Ada, Bo, Cy]`, `umsatz: [10.0, 2.0, 0.0]`",
    r'''
def umsatz_pro_kunde(kunden: pd.DataFrame, bestellungen: pd.DataFrame,
                     artikel: pd.DataFrame) -> pd.DataFrame:
    """Umsatz je Kunde (alle Kunden, auch ohne Bestellung)."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Beispiel", lambda: erwarte(umsatz_pro_kunde(*_laden()), pd.DataFrame({"name": ["Ada", "Bo", "Cy"], "umsatz": [10.0, 2.0, 0.0]}))),
("unbekannter Artikel ignoriert", lambda: erwarte(float(umsatz_pro_kunde(*_laden()).set_index("name").loc["Bo", "umsatz"]), 2.0)),
("Kunde ohne Bestellung → 0.0", lambda: erwarte(float(umsatz_pro_kunde(*_laden()).set_index("name").loc["Cy", "umsatz"]), 0.0)),
("Gleichstand → alphabetisch", lambda: erwarte(umsatz_pro_kunde(*_gleichstand())["name"].tolist(), ["Abe", "Zoe"])),
("keine Bestellungen → alle 0.0", lambda: erwarte(umsatz_pro_kunde(_laden()[0], _leer(), _laden()[2])["umsatz"].tolist(), [0.0, 0.0, 0.0])),
''',
    r'''
def umsatz_pro_kunde(kunden, bestellungen, artikel):  # REF
    posten = bestellungen.merge(artikel, on="artikel", how="inner")
    posten["umsatz"] = posten["menge"] * posten["preis"]
    summe = posten.groupby("kunde_id")["umsatz"].sum().reset_index()
    erg = kunden.merge(summe, on="kunde_id", how="left")
    erg["umsatz"] = erg["umsatz"].fillna(0.0)
    erg = erg.sort_values(["umsatz", "name"], ascending=[False, True])
    return erg[["name", "umsatz"]].reset_index(drop=True)
''',
    [
        "Welche Zeilen sollen beim Verbinden von Bestellungen und Artikeln **verschwinden**, und welche dürfen beim Verbinden mit den Kunden **nicht** verschwinden?",
        "`how=\"inner\"` behält nur Schlüssel, die es in beiden Tabellen gibt. `how=\"left\"` behält alle Zeilen der linken Tabelle und füllt Lücken mit `NaN`. `sort_values` kann pro Spalte eine eigene Richtung haben.",
        "1) Bestellungen + Preise (inner) → Postenumsatz berechnen. 2) Pro Kunde summieren. 3) An die Kundentabelle hängen (left) → Lücken füllen. 4) Sortieren (zwei Richtungen), Spalten wählen, Index zurücksetzen.",
    ],
    vor=r'''
def _laden():
    kunden = pd.DataFrame({"kunde_id": [1, 2, 3], "name": ["Ada", "Bo", "Cy"]})
    bestellungen = pd.DataFrame({
        "kunde_id": [1, 1, 2, 1, 2],
        "artikel": ["Stift", "Heft", "Heft", "Stift", "Lineal"],
        "menge": [3, 2, 1, 1, 4],
    })
    artikel = pd.DataFrame({"artikel": ["Stift", "Heft", "Radierer"], "preis": [1.5, 2.0, 0.8]})
    return kunden, bestellungen, artikel


def _gleichstand():
    kunden = pd.DataFrame({"kunde_id": [1, 2], "name": ["Zoe", "Abe"]})
    bestellungen = pd.DataFrame({"kunde_id": [1, 2], "artikel": ["Heft", "Heft"], "menge": [1, 1]})
    return kunden, bestellungen, _laden()[2]


def _leer():
    return pd.DataFrame({
        "kunde_id": pd.Series([], dtype=int),
        "artikel": pd.Series([], dtype=str),
        "menge": pd.Series([], dtype=int),
    })
''',
))
