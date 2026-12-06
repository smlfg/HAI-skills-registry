from core import Aufgabe

THEORIE = r'''
---
## Thema 4 – Visualisierung mit Matplotlib (und Seaborn)

**Kurz und knapp (Sitzung 7, Intermediate Python 5):**

- **Figure** = die ganze Zeichenfläche, **Axes** = ein einzelnes Diagramm darin. `fig, ax = plt.subplots()` liefert ein **Tupel**. `plt.subplots(2, 2)` liefert für `axes` ein 2×2-**Array** von Axes.
- Objektorientiert arbeiten: `ax.plot`, `ax.bar`, `ax.scatter`, `ax.hist`, `ax.imshow`; `ax.set_title`, `ax.set_xlabel`, `ax.set_ylabel`, `ax.legend()` (braucht `label=` beim Zeichnen).
- `plt.plot(...)` zeichnet auf die **gerade aktive** Axes. Das ist praktisch, verwirrt aber in Funktionen und Schleifen.
- In diesem Notebook geben Plot-Funktionen `(fig, ax)` zurück und rufen **kein** `plt.show()` auf. So lassen sich die Diagramme automatisch prüfen.
- **Seaborn** baut auf Matplotlib auf und arbeitet direkt mit DataFrames, zum Beispiel `sns.barplot(data=df, x="modul", y="note")` oder `sns.heatmap(m, annot=True)`. Jede Seaborn-Funktion gibt ein Matplotlib-`Axes` zurück. Was du hier über Axes lernst, gilt also auch dort. Seaborn ist optional (siehe README).

Prüfen kannst du ein Diagramm über seine Objekte: `ax.lines`, `ax.patches` (Balken), `ax.collections` (Scatter), `ax.images`, `ax.texts`, `ax.get_title()`.
'''

A = []

A.append(Aufgabe(
    "T4", 1, "Ein Liniendiagramm",
    "Figure und Axes mit `plt.subplots` erzeugen und eine Linie zeichnen.",
    "Schreibe `linien_plot(x, y, titel)`. Die Funktion erstellt **eine** Figure mit **einer** Axes, zeichnet `y` über `x` als Linie, setzt den Titel und gibt `(fig, ax)` zurück. Kein `plt.show()`.",
    "`fig, ax = linien_plot([1, 2, 3], [2, 4, 1], \"Test\")` → `len(ax.lines) == 1`, `ax.get_title() == \"Test\"`",
    r'''
def linien_plot(x, y, titel: str):
    """Liniendiagramm; gibt (fig, ax) zurück."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("gibt (Figure, Axes) zurück", lambda: _typen(linien_plot([1, 2, 3], [2, 4, 1], "T"))),
("genau eine Linie", lambda: erwarte(len(linien_plot([1, 2, 3], [2, 4, 1], "T")[1].lines), 1)),
("x-Daten", lambda: erwarte(np.asarray(linien_plot([1, 2, 3], [2, 4, 1], "T")[1].lines[0].get_xdata()), np.array([1, 2, 3]))),
("y-Daten", lambda: erwarte(np.asarray(linien_plot([1, 2, 3], [2, 4, 1], "T")[1].lines[0].get_ydata()), np.array([2, 4, 1]))),
("Titel", lambda: erwarte(linien_plot([0], [0], "Mein Titel")[1].get_title(), "Mein Titel")),
''',
    r'''
def linien_plot(x, y, titel):  # REF
    fig, ax = plt.subplots()
    ax.plot(x, y)
    ax.set_title(titel)
    return fig, ax
''',
    [
        "Was ist der Unterschied zwischen der Zeichenfläche und dem Diagramm darin? Welche Funktion liefert beides auf einmal?",
        "`plt.subplots()` gibt ein Tupel `(Figure, Axes)` zurück. Zeichne und beschrifte über Methoden der **Axes**.",
        "Drei Zeilen: erzeugen, zeichnen, Titel setzen. Danach beides zurückgeben.",
    ],
    vor=r'''
import matplotlib.figure
import matplotlib.axes


def _typen(ergebnis):
    fig, ax = ergebnis
    return isinstance(fig, matplotlib.figure.Figure) and isinstance(ax, matplotlib.axes.Axes)
''',
))

A.append(Aufgabe(
    "T4", 2, "Achsen beschriften",
    "Mit einer vorhandenen Axes arbeiten und verstehen, was `plt.subplots()` zurückgibt.",
    "Schreibe `beschrifte(ax, titel, xlabel, ylabel)`. Die Funktion setzt Titel und beide Achsenbeschriftungen auf der **übergebenen** Axes und gibt **dieselbe** Axes zurück. Erzeuge keine neue Figure.\n\nSag außerdem voraus: Welchen Typnamen hat der Rückgabewert von `plt.subplots()`, also ohne Entpacken?",
    "`ax = beschrifte(ax, \"Noten\", \"Semester\", \"Note\")` → `ax.get_xlabel() == \"Semester\"`",
    r'''
def beschrifte(ax, titel: str, xlabel: str, ylabel: str):
    """Setzt Titel und Achsenbeschriftungen; gibt ax zurück."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_subplots_typ = None  # TODO: Typname als String
''',
    r'''
("Titel", lambda: erwarte(beschrifte(plt.subplots()[1], "Noten", "Semester", "Note").get_title(), "Noten")),
("x-Beschriftung", lambda: erwarte(beschrifte(plt.subplots()[1], "N", "Semester", "Note").get_xlabel(), "Semester")),
("y-Beschriftung", lambda: erwarte(beschrifte(plt.subplots()[1], "N", "Semester", "Note").get_ylabel(), "Note")),
("gibt dieselbe Axes zurück", lambda: _dieselbe_axes()),
("keine neue Figure", lambda: _keine_neue_figure()),
("Vorhersage", lambda: vorhersage(vorhersage_subplots_typ, type(plt.subplots()).__name__)),
''',
    r'''
def beschrifte(ax, titel, xlabel, ylabel):  # REF
    ax.set_title(titel)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    return ax


vorhersage_subplots_typ = "tuple"
''',
    [
        "Wenn eine Funktion ein Objekt übergeben bekommt und es verändert: Muss sie dann etwas Neues erzeugen?",
        "Axes-Objekte sind **veränderbar**. `set_…`-Methoden ändern das Objekt selbst. Funktionen wie `plt.subplots()` mit mehreren Rückgabewerten liefern in Python ein Tupel.",
        "Drei `set_…`-Aufrufe auf dem Parameter, dann den Parameter zurückgeben.",
    ],
    vor=r'''
def _dieselbe_axes():
    fig, ax = plt.subplots()
    return beschrifte(ax, "a", "b", "c") is ax


def _keine_neue_figure():
    plt.close("all")
    fig, ax = plt.subplots()
    beschrifte(ax, "a", "b", "c")
    return erwarte(len(plt.get_fignums()), 1, "Anzahl Figures:")
''',
))

A.append(Aufgabe(
    "T4", 3, "Balkendiagramm aus einem Dict",
    "Kategoriale Daten als Balken darstellen.",
    "Schreibe `balken(haeufigkeiten)`. `haeufigkeiten` ist ein Dict Kategorie → Anzahl. Zeichne ein Balkendiagramm mit den Balken **in Dict-Reihenfolge** und der y-Beschriftung `\"Anzahl\"`. Gib `(fig, ax)` zurück.",
    "`balken({\"AKI\": 5, \"SEB\": 3, \"WIN\": 4})` → 3 Balken mit den Höhen 5, 3, 4 und den x-Beschriftungen AKI, SEB, WIN",
    r'''
def balken(haeufigkeiten: dict):
    """Balkendiagramm Kategorie → Anzahl; gibt (fig, ax) zurück."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("3 Balken", lambda: erwarte(len(balken({"AKI": 5, "SEB": 3, "WIN": 4})[1].patches), 3)),
("Höhen in Dict-Reihenfolge", lambda: erwarte([p.get_height() for p in balken({"WIN": 4, "AKI": 5})[1].patches], [4, 5])),
("Kategorien an der x-Achse", lambda: erwarte(_xlabels(balken({"AKI": 5, "SEB": 3, "WIN": 4})[1]), ["AKI", "SEB", "WIN"])),
("y-Beschriftung", lambda: erwarte(balken({"A": 1})[1].get_ylabel(), "Anzahl")),
''',
    r'''
def balken(haeufigkeiten):  # REF
    fig, ax = plt.subplots()
    ax.bar(list(haeufigkeiten.keys()), list(haeufigkeiten.values()))
    ax.set_ylabel("Anzahl")
    return fig, ax
''',
    [
        "Was brauchst du für ein Balkendiagramm? Wo stehen diese beiden Dinge im Dict?",
        "`ax.bar(x, hoehen)` akzeptiert für `x` auch **Strings** und macht daraus Kategorien. Dicts behalten ihre Einfügereihenfolge, `keys()` und `values()` passen zueinander.",
        "Figure/Axes erzeugen → Balken mit Schlüsseln und Werten (als Listen) zeichnen → y-Beschriftung → zurückgeben.",
    ],
    vor=r'''
def _xlabels(ax):
    ax.figure.canvas.draw()
    return [t.get_text() for t in ax.get_xticklabels()]
''',
))

A.append(Aufgabe(
    "T4", 4, "Streudiagramm mit Farbe",
    "Punktwolken mit `scatter` zeichnen und Darstellungsparameter setzen.",
    "Schreibe `streu_plot(x, y, farbe)`. Die Funktion zeichnet ein Streudiagramm mit allen Punkten in der Farbe `farbe` und den Achsenbeschriftungen `\"x\"` und `\"y\"`. Gib `(fig, ax)` zurück.",
    "`streu_plot([1, 2, 3], [3, 1, 2], \"red\")` → 3 rote Punkte",
    r'''
def streu_plot(x, y, farbe: str):
    """Streudiagramm in einer Farbe; gibt (fig, ax) zurück."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("eine Punktwolke", lambda: erwarte(len(streu_plot([1, 2, 3], [3, 1, 2], "red")[1].collections), 1)),
("Koordinaten", lambda: erwarte(np.asarray(streu_plot([1, 2, 3], [3, 1, 2], "red")[1].collections[0].get_offsets()), np.array([[1, 3], [2, 1], [3, 2]]))),
("Farbe", lambda: erwarte(tuple(streu_plot([1, 2], [1, 2], "red")[1].collections[0].get_facecolor()[0]), to_rgba("red"))),
("keine Linie gezeichnet", lambda: erwarte(len(streu_plot([1, 2], [1, 2], "blue")[1].lines), 0)),
("Achsenbeschriftung", lambda: erwarte((streu_plot([1], [1], "k")[1].get_xlabel(), streu_plot([1], [1], "k")[1].get_ylabel()), ("x", "y"))),
''',
    r'''
def streu_plot(x, y, farbe):  # REF
    fig, ax = plt.subplots()
    ax.scatter(x, y, color=farbe)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    return fig, ax
''',
    [
        "Was unterscheidet ein Streudiagramm von einem Liniendiagramm, nur das Aussehen oder auch die Bedeutung?",
        "`ax.scatter` erzeugt eine *Collection* von Punkten (keine Line). Die Farbe übergibst du als Schlüsselwort-Argument.",
        "Erzeugen → `scatter` mit Farbparameter → zwei Achsenbeschriftungen → zurückgeben.",
    ],
    vor=r'''
from matplotlib.colors import to_rgba
''',
))

A.append(Aufgabe(
    "T4", 5, "Zwei Diagramme nebeneinander",
    "Mit mehreren Axes arbeiten und die Form des `axes`-Arrays verstehen.",
    "Schreibe `zwei_plots(werte)`. Die Funktion erzeugt eine Figure mit **1 Zeile, 2 Spalten**. Links: `werte` als Linie. Rechts: ein **Histogramm** von `werte` mit **5 Bins**. Gib `(fig, axes)` zurück, wobei `axes` das Array aus `plt.subplots` ist.\n\nSag außerdem voraus: Welche `shape` hat `axes` bei `fig, axes = plt.subplots(2, 3)`?",
    "`fig, axes = zwei_plots([1, 3, 2, 5, 4, 2])` → `len(fig.axes) == 2`, rechts 5 Balken",
    r'''
def zwei_plots(werte: list):
    """Links Linie, rechts Histogramm (5 Bins); gibt (fig, axes) zurück."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_axes_shape = None  # TODO: Tupel
''',
    r'''
("2 Axes in der Figure", lambda: erwarte(len(zwei_plots([1, 3, 2, 5, 4, 2])[0].axes), 2)),
("axes hat shape (2,)", lambda: erwarte(np.shape(zwei_plots([1, 3, 2])[1]), (2,))),
("links: Linie mit den Werten", lambda: erwarte(np.asarray(zwei_plots([1, 3, 2])[1][0].lines[0].get_ydata()), np.array([1, 3, 2]))),
("rechts: 5 Bins", lambda: erwarte(len(zwei_plots([1, 3, 2, 5, 4, 2])[1][1].patches), 5)),
("rechts: Summe der Höhen = Anzahl Werte", lambda: erwarte(sum(p.get_height() for p in zwei_plots([1, 3, 2, 5, 4, 2])[1][1].patches), 6.0)),
("Vorhersage", lambda: vorhersage(vorhersage_axes_shape, np.shape(plt.subplots(2, 3)[1]))),
''',
    r'''
def zwei_plots(werte):  # REF
    fig, axes = plt.subplots(1, 2)
    axes[0].plot(werte)
    axes[1].hist(werte, bins=5)
    return fig, axes


vorhersage_axes_shape = (2, 3)
''',
    [
        "Wenn `plt.subplots(1, 2)` zwei Diagramme erzeugt: Wie greifst du auf das linke, wie auf das rechte zu?",
        "Bei mehreren Diagrammen ist `axes` ein NumPy-Array von Axes, indiziert wie jedes Array. `ax.hist` hat einen Parameter für die Anzahl der Bins.",
        "Einmal `subplots` mit Zeilen und Spalten aufrufen → das erste Element bekommt die Linie, das zweite das Histogramm → beides zurückgeben.",
    ],
))

A.append(Aufgabe(
    "T4", 6, "Histogramm mit Plausibilitätsprüfung",
    "Ungültige Eingaben erkennen, bevor gezeichnet wird. Matplotlib meldet nicht jeden Unsinn selbst.",
    "Schreibe `histogramm(werte, bins)`. Die Funktion zeichnet ein Histogramm mit `bins` Bins und dem Titel `\"n = <Anzahl Werte>\"`. Bei einer **leeren** Werteliste oder `bins < 1` soll ein `ValueError` entstehen, **bevor** eine Figure erzeugt wird. Gib `(fig, ax)` zurück.",
    "- `histogramm([1, 2, 2, 3], 3)[1].get_title()` → `\"n = 4\"`\n- `histogramm([], 5)` → `ValueError` (Matplotlib würde hier einfach ein leeres Bild zeichnen)",
    r'''
def histogramm(werte: list, bins: int):
    """Histogramm mit Titel 'n = …'; ValueError bei leerer Liste oder bins < 1."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Anzahl Bins", lambda: erwarte(len(histogramm([1, 2, 2, 3, 7], 4)[1].patches), 4)),
("Summe der Höhen = n", lambda: erwarte(sum(p.get_height() for p in histogramm([1, 2, 2, 3, 7], 4)[1].patches), 5.0)),
("Titel n = 4", lambda: erwarte(histogramm([1, 2, 2, 3], 3)[1].get_title(), "n = 4")),
("leer → ValueError", lambda: wirft(ValueError, histogramm, [], 5)),
("bins = 0 → ValueError", lambda: wirft(ValueError, histogramm, [1, 2], 0)),
("bei Fehler keine Figure erzeugt", lambda: _keine_figure_bei_fehler()),
''',
    r'''
def histogramm(werte, bins):  # REF
    if len(werte) == 0 or bins < 1:
        raise ValueError("leere Werte oder bins < 1")
    fig, ax = plt.subplots()
    ax.hist(werte, bins=bins)
    ax.set_title(f"n = {len(werte)}")
    return fig, ax
''',
    [
        "Was zeichnet Matplotlib bei `ax.hist([])`? Ist das ein sinnvolles Ergebnis, und würde es jemand bemerken?",
        "*Guard Clauses*: Ungültige Eingaben prüfst du **am Anfang** der Funktion und brichst mit einer Exception ab. Erst danach kommt die eigentliche Arbeit.",
        "Prüfung (zwei Bedingungen) → bei Fehler `raise` → sonst erzeugen, Histogramm zeichnen, Titel per f-String setzen, zurückgeben.",
    ],
    vor=r'''
def _keine_figure_bei_fehler():
    plt.close("all")
    try:
        histogramm([], 3)
    except ValueError:
        pass
    return erwarte(len(plt.get_fignums()), 0, "offene Figures nach dem Fehler:")
''',
))

A.append(Aufgabe(
    "T4", 7, "Debugging: Mehrere Linien, eine Legende",
    "Den Unterschied zwischen „neue Figure pro Schleifendurchlauf“ und „eine Axes für alles“ erkennen und Legenden richtig nutzen.",
    "`mehrere_linien(serien)` soll **alle** Serien (Dict Name → Werte) als Linien in **ein** Diagramm zeichnen, jede mit ihrem Namen in einer Legende. Die Version unten tut das nicht.\n\n1. Sag voraus, wie viele Figures die fehlerhafte Version für 3 Serien erzeugt.\n2. Repariere die Funktion.",
    "`fig, ax = mehrere_linien({\"Mathe\": [2, 3], \"Prog\": [1, 2], \"BWL\": [3, 3]})` → `len(ax.lines) == 3`, Legende: Mathe, Prog, BWL",
    r'''
def mehrere_linien(serien: dict):
    """Alle Serien in EIN Diagramm mit Legende; gibt (fig, ax) zurück."""
    # TODO: Diese Version ist fehlerhaft. Repariere sie.
    for name, werte in serien.items():
        fig, ax = plt.subplots()
        ax.plot(werte)
    return fig, ax


vorhersage_figuren = None  # TODO: Anzahl Figures der FEHLERHAFTEN Version bei 3 Serien
''',
    r'''
("alle Linien in einer Axes", lambda: erwarte(len(mehrere_linien(_serien())[1].lines), 3)),
("genau eine Figure", lambda: _eine_figure()),
("Linien tragen die Namen", lambda: erwarte([l.get_label() for l in mehrere_linien(_serien())[1].lines], ["Mathe", "Prog", "BWL"])),
("Legende vorhanden", lambda: erwarte([t.get_text() for t in mehrere_linien(_serien())[1].get_legend().get_texts()], ["Mathe", "Prog", "BWL"])),
("Vorhersage", lambda: vorhersage(vorhersage_figuren, _figuren_der_buggy_version())),
''',
    r'''
def mehrere_linien(serien):  # REF
    fig, ax = plt.subplots()
    for name, werte in serien.items():
        ax.plot(werte, label=name)
    ax.legend()
    return fig, ax


vorhersage_figuren = 3
''',
    [
        "Welche Zeile wird in der Schleife **jedes Mal** ausgeführt, die eigentlich nur **einmal** laufen sollte? Und woher weiß eine Legende, welche Linie wie heißt?",
        "Was einmal passieren soll (Figure erzeugen, Legende anzeigen), gehört **vor** oder **nach** die Schleife. Linien bekommen ihren Legendennamen über den Parameter `label`.",
        "Erzeugen vor der Schleife → in der Schleife nur zeichnen (mit `label`) → nach der Schleife Legende → zurückgeben.",
    ],
    vor=r'''
def _serien():
    return {"Mathe": [2, 3], "Prog": [1, 2], "BWL": [3, 3]}


def _eine_figure():
    plt.close("all")
    mehrere_linien(_serien())
    return erwarte(len(plt.get_fignums()), 1, "Anzahl Figures:")


def _figuren_der_buggy_version():
    plt.close("all")
    for name, werte in _serien().items():
        fig, ax = plt.subplots()
        ax.plot(werte)
    anzahl = len(plt.get_fignums())
    plt.close("all")
    return anzahl
''',
))

A.append(Aufgabe(
    "T4", 8, "Pandas trifft Matplotlib",
    "Eine Pandas-Aggregation direkt visualisieren, mit Sortierung und Referenzlinie.",
    "Schreibe `plot_mittel_pro_studiengang(df)`. Die Funktion zeichnet ein Balkendiagramm der **Durchschnittsnote pro Studiengang**, **absteigend** sortiert (schlechteste zuerst). Dazu kommt eine **waagerechte Linie bei 4.0** (Bestehensgrenze) und die y-Beschriftung `\"Durchschnittsnote\"`. Gib `(fig, ax)` zurück. `df` bleibt unverändert.",
    "Mit `beispiel_noten()`: Balkenreihenfolge `WIN` (3.175), `SEB` (≈2.57), `AKI` (2.06), dazu eine Linie bei y = 4.0",
    r'''
def plot_mittel_pro_studiengang(df: pd.DataFrame):
    """Balken: Durchschnitt je Studiengang (absteigend) + Linie bei 4.0."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Balkenhöhen absteigend", lambda: erwarte([p.get_height() for p in plot_mittel_pro_studiengang(beispiel_noten())[1].patches], [12.7 / 4, 7.7 / 3, 10.3 / 5])),
("Reihenfolge der Kategorien", lambda: erwarte(_xlabels8(plot_mittel_pro_studiengang(beispiel_noten())[1]), ["WIN", "SEB", "AKI"])),
("Linie bei 4.0", lambda: _linie_bei_4()),
("y-Beschriftung", lambda: erwarte(plot_mittel_pro_studiengang(beispiel_noten())[1].get_ylabel(), "Durchschnittsnote")),
("df unverändert", lambda: _df_unveraendert_t4()),
''',
    r'''
def plot_mittel_pro_studiengang(df):  # REF
    mittel = df.groupby("studiengang")["note"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots()
    ax.bar(mittel.index, mittel.values)
    ax.axhline(4.0, color="red", linestyle="--")
    ax.set_ylabel("Durchschnittsnote")
    return fig, ax
''',
    [
        "Welche zwei Schritte aus Thema 3 brauchst du, bevor überhaupt gezeichnet wird?",
        "Eine aggregierte Series bringt ihre Kategorien im **Index** und die Höhen in den **Werten** mit. Für waagerechte Referenzlinien über die ganze Breite gibt es eine eigene Axes-Methode (`axh…`).",
        "Gruppieren + mitteln + absteigend sortieren → erzeugen → Balken aus Index und Werten → Referenzlinie → Beschriftung → zurückgeben.",
    ],
    vor=r'''
def _xlabels8(ax):
    ax.figure.canvas.draw()
    return [t.get_text() for t in ax.get_xticklabels()]


def _linie_bei_4():
    ax = plot_mittel_pro_studiengang(beispiel_noten())[1]
    return any(np.allclose(np.asarray(l.get_ydata(), dtype=float), 4.0) for l in ax.lines)


def _df_unveraendert_t4():
    df = beispiel_noten()
    plot_mittel_pro_studiengang(df)
    return erwarte(df, beispiel_noten(), "df verändert –")
''',
))

A.append(Aufgabe(
    "T4", 9, "Dashboard mit 2×2 Diagrammen (Prüfungsniveau)",
    "Mehrere Plot-Typen, Subplot-Indizierung und Pandas-Aggregationen in einer Figure kombinieren.",
    "Schreibe `dashboard(df)` für einen DataFrame wie `beispiel_noten()`. Erzeuge eine 2×2-Figure mit dem Gesamttitel `\"Test-Dashboard\"` (`suptitle`):\n\n| Position | Inhalt | Titel |\n|---|---|---|\n| oben links | Histogramm der Noten, 5 Bins | `\"Notenverteilung\"` |\n| oben rechts | Balken: Anzahl Einträge pro Studiengang (alphabetisch) | `\"Teilnehmende\"` |\n| unten links | Linie: Durchschnittsnote pro Semester (x = Semester aufsteigend) | `\"Verlauf\"` |\n| unten rechts | Streudiagramm Semester (x) gegen Note (y) | `\"Einzelnoten\"` |\n\nGib `(fig, axes)` zurück.",
    "Mit `beispiel_noten()`: oben rechts die Höhen `[5, 3, 4]`, unten links die y-Werte `[2.625, 2.425]`",
    r'''
def dashboard(df: pd.DataFrame):
    """2x2-Dashboard; gibt (fig, axes) zurück."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("axes ist 2×2", lambda: erwarte(np.shape(_dash()[1]), (2, 2))),
("Titel der vier Diagramme", lambda: erwarte([a.get_title() for a in _dash()[1].flat], ["Notenverteilung", "Teilnehmende", "Verlauf", "Einzelnoten"])),
("Gesamttitel", lambda: erwarte(_dash()[0].get_suptitle(), "Test-Dashboard")),
("Histogramm: 5 Bins, 12 Werte", lambda: erwarte((len(_dash()[1][0, 0].patches), sum(p.get_height() for p in _dash()[1][0, 0].patches)), (5, 12.0))),
("Balken pro Studiengang", lambda: erwarte([p.get_height() for p in _dash()[1][0, 1].patches], [5, 3, 4])),
("Linie: Mittel pro Semester", lambda: erwarte(np.asarray(_dash()[1][1, 0].lines[0].get_ydata(), dtype=float), np.array([2.625, 2.425]))),
("Linie: x = Semester", lambda: erwarte(np.asarray(_dash()[1][1, 0].lines[0].get_xdata(), dtype=float), np.array([1.0, 2.0]))),
("Streudiagramm: 12 Punkte", lambda: erwarte(len(_dash()[1][1, 1].collections[0].get_offsets()), 12)),
''',
    r'''
def dashboard(df):  # REF
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    fig.suptitle("Test-Dashboard")
    axes[0, 0].hist(df["note"], bins=5)
    axes[0, 0].set_title("Notenverteilung")
    anzahl = df.groupby("studiengang").size()
    axes[0, 1].bar(anzahl.index, anzahl.values)
    axes[0, 1].set_title("Teilnehmende")
    verlauf = df.groupby("semester")["note"].mean()
    axes[1, 0].plot(verlauf.index, verlauf.values, marker="o")
    axes[1, 0].set_title("Verlauf")
    axes[1, 1].scatter(df["semester"], df["note"])
    axes[1, 1].set_title("Einzelnoten")
    return fig, axes
''',
    [
        "Wie sprichst du in einem 2×2-Array „unten links“ an? Welche Aggregation brauchst du für oben rechts, welche für unten links?",
        "Bei `plt.subplots(2, 2)` ist `axes[zeile, spalte]` eine Axes. Jedes Teildiagramm ist eine kleine Aufgabe aus den Aufgaben 1–8. `groupby` sortiert die Schlüssel automatisch.",
        "Erzeugen + Gesamttitel → dann vier Blöcke nacheinander, je Block: Daten vorbereiten (ggf. `groupby`), zeichnen, Titel setzen.",
    ],
    vor=r'''
def _dash():
    return dashboard(beispiel_noten())
''',
))

A.append(Aufgabe(
    "T4", 10, "Transfer: Heatmap von Hand",
    "Eine Matrix als Bild darstellen, beschriften und annotieren. Das ist genau das, was `sns.heatmap(annot=True)` intern tut.",
    "Ein Lernplan als Matrix: Zeilen = Wochentage, Spalten = Fächer, Werte = Lernstunden. Schreibe `heatmap(matrix, zeilen, spalten, titel)`:\n\n- Matrix mit `imshow` als Farbbild darstellen\n- eine **Farbleiste** (`colorbar`) hinzufügen\n- x-Ticks mit `spalten` und y-Ticks mit `zeilen` beschriften\n- **jede Zelle** mit ihrem Wert als Text annotieren, **eine Nachkommastelle**, zeilenweise von oben links\n- Titel setzen; `(fig, ax)` zurückgeben (`ax` = die Axes mit dem Bild)",
    "`heatmap(np.array([[1, 2.5], [0, 3]]), [\"Mo\", \"Di\"], [\"Mathe\", \"Prog\"], \"Lernplan\")` → 4 Texte `['1.0', '2.5', '0.0', '3.0']`",
    r'''
def heatmap(matrix: np.ndarray, zeilen: list, spalten: list, titel: str):
    """Annotierte Heatmap mit Farbleiste; gibt (fig, ax) zurück."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("ein Bild mit den Matrixwerten", lambda: erwarte(np.asarray(_hm()[1].images[0].get_array()), _lernplan())),
("Farbleiste (2 Axes in der Figure)", lambda: erwarte(len(_hm()[0].axes), 2)),
("Spaltenbeschriftung", lambda: erwarte([t.get_text() for t in _hm()[1].get_xticklabels()], ["Mathe", "Prog", "BWL"])),
("Zeilenbeschriftung", lambda: erwarte([t.get_text() for t in _hm()[1].get_yticklabels()], ["Mo", "Di"])),
("Annotationen zeilenweise, 1 Nachkommastelle", lambda: erwarte([t.get_text() for t in _hm()[1].texts], ["2.0", "1.5", "0.0", "0.5", "3.0", "1.0"])),
("Titel", lambda: erwarte(_hm()[1].get_title(), "Lernplan")),
''',
    r'''
def heatmap(matrix, zeilen, spalten, titel):  # REF
    fig, ax = plt.subplots()
    bild = ax.imshow(matrix)
    fig.colorbar(bild, ax=ax)
    ax.set_xticks(range(len(spalten)), labels=spalten)
    ax.set_yticks(range(len(zeilen)), labels=zeilen)
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            ax.text(j, i, f"{matrix[i, j]:.1f}", ha="center", va="center")
    ax.set_title(titel)
    return fig, ax
''',
    [
        "Bei `imshow`: Liegt Zeile `i`, Spalte `j` der Matrix bei den Koordinaten `(x=i, y=j)` oder bei `(x=j, y=i)`?",
        "`imshow` liefert ein Bild-Objekt, das `fig.colorbar` braucht. Ticks setzt du an den Positionen `0 … n-1` und gibst die Beschriftungen mit. `ax.text(x, y, s)` platziert Text in **Datenkoordinaten**, also x = Spalte, y = Zeile.",
        "Erzeugen → Bild zeichnen und Rückgabe merken → Farbleiste → x- und y-Ticks mit Labels → verschachtelte Schleife über Zeilen und Spalten mit formatiertem Text → Titel → zurückgeben.",
    ],
    vor=r'''
def _lernplan():
    return np.array([[2.0, 1.5, 0.0], [0.5, 3.0, 1.0]])


def _hm():
    return heatmap(_lernplan(), ["Mo", "Di"], ["Mathe", "Prog", "BWL"], "Lernplan")
''',
))
