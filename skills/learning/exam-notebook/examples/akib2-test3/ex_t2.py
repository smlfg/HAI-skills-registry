from core import Aufgabe

THEORIE = r'''
---
## Thema 2 – NumPy (Advanced Computation)

**Kurz und knapp (Sitzung 8, Intermediate Python 6). Dieses Thema ist erschlossen, nicht bestätigt (siehe `EXAM_SCOPE.md`):**

- `np.array`, `np.arange`, `np.linspace`, `np.zeros`, `np.ones`. Attribute: `shape`, `ndim`, `dtype`, `size`.
- **Vektorisierung:** Operatoren wirken **elementweise** (`a * 2`, `a + b`). Bei Listen bedeutet `[1, 2] * 2` dagegen Wiederholung.
- `reshape(zeilen, -1)`: `-1` heißt „rechne die Größe selbst aus“.
- `axis=0` fasst **entlang der Zeilen** zusammen, also pro Spalte. `axis=1` fasst pro Zeile zusammen.
- **Boolesche Masken:** `a[a > 3]`. Verknüpft wird mit `&` und `|` (nicht `and`/`or`), mit Klammern.
- **Broadcasting:** Formen werden **von rechts** verglichen. `keepdims=True` erhält die Achse.
- **Views und Kopien:** Ein Slice ist eine *View*, Änderungen schlagen aufs Original durch. Brauchst du eine Kopie, nimm `.copy()`.
- `np.nan` plus `np.nanmean` und `np.nansum` für fehlende Werte.
'''

A = []

A.append(Aufgabe(
    "T2", 1, "Quadratzahlen ohne Schleife",
    "Arrays mit `np.arange` erzeugen und elementweise rechnen.",
    "Schreibe `quadrate(n)`. Die Funktion gibt ein **NumPy-Array** mit den Quadraten von `0` bis `n-1` zurück. Verwende **keine** Python-Schleife und keine Comprehension.",
    "- `quadrate(5)` → `array([ 0,  1,  4,  9, 16])`\n- `quadrate(0)` → `array([], dtype=int64)`",
    r'''
def quadrate(n: int) -> np.ndarray:
    """Quadrate von 0 bis n-1 als Array, ohne Schleife."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Rückgabe ist ndarray", lambda: isinstance(quadrate(3), np.ndarray)),
("Werte für n=5", lambda: erwarte(quadrate(5), np.array([0, 1, 4, 9, 16]))),
("Ganzzahl-dtype", lambda: erwarte(quadrate(4).dtype.kind, "i")),
("n = 0 → leeres Array", lambda: erwarte(quadrate(0).shape, (0,))),
("großes n", lambda: erwarte(int(quadrate(1001)[-1]), 1000000)),
''',
    r'''
def quadrate(n):  # REF
    return np.arange(n) ** 2
''',
    [
        "Welche NumPy-Funktion entspricht `range`? Was passiert, wenn du ein ganzes Array mit `**` potenzierst?",
        "NumPy-Operatoren wirken **elementweise** auf das ganze Array. Das nennt man Vektorisierung. Sie ersetzt die Schleife.",
        "Ein Ausdruck reicht: erst die Zahlenfolge erzeugen, dann eine arithmetische Operation auf das ganze Array anwenden.",
    ],
))

A.append(Aufgabe(
    "T2", 2, "Liste in Matrix umformen",
    "`reshape` mit `-1` nutzen und das Verhalten bei unpassender Größe kennen.",
    "Schreibe `als_matrix(werte, zeilen)`. Die Funktion macht aus einer flachen Liste ein 2D-Array mit `zeilen` Zeilen und berechnet die Spaltenzahl automatisch. Geht das nicht auf, soll ein `ValueError` entstehen.\n\nSag außerdem voraus: Was ist `np.arange(12).reshape(3, -1).shape`? Gib ein Tupel an.",
    "- `als_matrix([1, 2, 3, 4, 5, 6], 2)` → `array([[1, 2, 3], [4, 5, 6]])`\n- `als_matrix([1, 2, 3], 2)` → `ValueError`",
    r'''
def als_matrix(werte: list, zeilen: int) -> np.ndarray:
    """Flache Liste → 2D-Array mit 'zeilen' Zeilen."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_shape = None  # TODO: Tupel
''',
    r'''
("2 Zeilen aus 6 Werten", lambda: erwarte(als_matrix([1, 2, 3, 4, 5, 6], 2), np.array([[1, 2, 3], [4, 5, 6]]))),
("eine Zeile", lambda: erwarte(als_matrix([7, 8, 9], 1).shape, (1, 3))),
("eine Spalte", lambda: erwarte(als_matrix([7, 8, 9], 3).shape, (3, 1))),
("ist 2-dimensional", lambda: erwarte(als_matrix([1, 2, 3, 4], 2).ndim, 2)),
("nicht teilbar → ValueError", lambda: wirft(ValueError, als_matrix, [1, 2, 3], 2)),
("Vorhersage shape", lambda: vorhersage(vorhersage_shape, np.arange(12).reshape(3, -1).shape)),
''',
    r'''
def als_matrix(werte, zeilen):  # REF
    return np.array(werte).reshape(zeilen, -1)


vorhersage_shape = (3, 4)
''',
    [
        "Wie viele Spalten bekommt eine Matrix mit 12 Werten und 3 Zeilen? Woher könnte NumPy das selbst wissen?",
        "Bei `reshape` muss die Gesamtzahl der Elemente gleich bleiben. Eine Dimension darfst du mit `-1` offenlassen, die rechnet NumPy aus. Passt es nicht, meldet sich NumPy selbst.",
        "Erst in ein Array umwandeln, dann umformen. Für den Fehlerfall brauchst du vermutlich keinen eigenen Code. Prüfe, welchen Fehler NumPy wirft.",
    ],
))

A.append(Aufgabe(
    "T2", 3, "Spaltenmittel und Zeilensummen",
    "Die Bedeutung von `axis` sicher anwenden.",
    "Schreibe `spalten_und_zeilen(m)`. Die Funktion gibt das Tupel `(mittel_pro_spalte, summe_pro_zeile)` zurück, beides als Arrays.\n\nSag außerdem voraus: Welche `shape` hat `np.ones((3, 4)).mean(axis=0)`?",
    "`m = np.array([[1, 2, 3], [4, 5, 6]])`\n\n- Mittel pro Spalte → `array([2.5, 3.5, 4.5])`\n- Summe pro Zeile → `array([ 6, 15])`",
    r'''
def spalten_und_zeilen(m: np.ndarray) -> tuple:
    """(Mittelwert jeder Spalte, Summe jeder Zeile)."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_achse = None  # TODO: Tupel
''',
    r'''
("Mittel pro Spalte", lambda: erwarte(spalten_und_zeilen(np.array([[1, 2, 3], [4, 5, 6]]))[0], np.array([2.5, 3.5, 4.5]))),
("Summe pro Zeile", lambda: erwarte(spalten_und_zeilen(np.array([[1, 2, 3], [4, 5, 6]]))[1], np.array([6, 15]))),
("quadratische Matrix (Achsen nicht verwechseln!)", lambda: erwarte(spalten_und_zeilen(np.array([[1, 0], [3, 0]]))[0], np.array([2.0, 0.0]))),
("Rückgabe ist Tupel", lambda: isinstance(spalten_und_zeilen(np.ones((2, 2))), tuple)),
("Vorhersage axis=0", lambda: vorhersage(vorhersage_achse, np.ones((3, 4)).mean(axis=0).shape)),
''',
    r'''
def spalten_und_zeilen(m):  # REF
    return m.mean(axis=0), m.sum(axis=1)


vorhersage_achse = (4,)
''',
    [
        "Wenn du „pro Spalte“ zusammenfasst: Welche Richtung verschwindet dabei, die Zeilen oder die Spalten?",
        "`axis=k` bedeutet: **diese Achse wird zusammengefasst** und verschwindet aus der Form. `(2, 3)` mit `axis=0` wird zu `(3,)`.",
        "Zwei Methodenaufrufe mit unterschiedlichem `axis`, als Tupel zurückgegeben.",
    ],
))

A.append(Aufgabe(
    "T2", 4, "Werte über einer Grenze",
    "Boolesche Masken zum Filtern und Zählen einsetzen.",
    "Schreibe `ueber_grenze(a, grenze)`. Die Funktion gibt das Tupel `(werte, anzahl)` zurück: alle Elemente **größer** als `grenze` als 1D-Array (bei 2D-Eingabe in Zeilenreihenfolge) und ihre Anzahl. Verwende keine Schleife.",
    "- `ueber_grenze(np.array([3, 8, 1, 9, 5]), 4)` → `(array([8, 9, 5]), 3)`\n- `ueber_grenze(np.array([[1, 7], [9, 2]]), 5)` → `(array([7, 9]), 2)`",
    r'''
def ueber_grenze(a: np.ndarray, grenze) -> tuple:
    """(Elemente > grenze, Anzahl dieser Elemente)."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Werte 1D", lambda: erwarte(ueber_grenze(np.array([3, 8, 1, 9, 5]), 4)[0], np.array([8, 9, 5]))),
("Anzahl 1D", lambda: erwarte(int(ueber_grenze(np.array([3, 8, 1, 9, 5]), 4)[1]), 3)),
("2D → 1D in Zeilenreihenfolge", lambda: erwarte(ueber_grenze(np.array([[1, 7], [9, 2]]), 5)[0], np.array([7, 9]))),
("strikt größer (Grenze selbst nicht)", lambda: erwarte(int(ueber_grenze(np.array([4, 4, 5]), 4)[1]), 1)),
("kein Treffer", lambda: erwarte(int(ueber_grenze(np.array([1, 2]), 10)[1]), 0)),
''',
    r'''
def ueber_grenze(a, grenze):  # REF
    maske = a > grenze
    return a[maske], int(maske.sum())
''',
    [
        "Was ergibt `np.array([3, 8, 1]) > 4`, und was kannst du mit diesem Ergebnis in eckigen Klammern anfangen?",
        "Ein Vergleich erzeugt ein **boolesches Array** (eine Maske). Damit indiziert liefert es nur die `True`-Stellen. `True` zählt beim Summieren als 1.",
        "Maske einmal berechnen und zweimal verwenden: einmal zum Auswählen, einmal zum Zählen.",
    ],
))

A.append(Aufgabe(
    "T2", 5, "Min-Max-Normierung",
    "Vektorisiert normieren und den Randfall „Division durch 0“ abfangen.",
    "Schreibe `normiere(a)`. Die Funktion skaliert die Werte linear auf `[0, 1]`: Das Minimum wird 0, das Maximum wird 1. Das Ergebnis ist ein **neues Float-Array**, das Original bleibt unverändert. Sind alle Werte gleich, gib ein Array aus Nullen zurück (ohne `nan`).",
    "- `normiere(np.array([2, 4, 6]))` → `array([0. , 0.5, 1. ])`\n- `normiere(np.array([5, 5, 5]))` → `array([0., 0., 0.])`",
    r'''
def normiere(a: np.ndarray) -> np.ndarray:
    """Min-Max-Normierung auf [0, 1]; konstante Arrays → Nullen."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("[2, 4, 6] → [0, 0.5, 1]", lambda: erwarte(normiere(np.array([2, 4, 6])), np.array([0.0, 0.5, 1.0]))),
("negative Werte", lambda: erwarte(normiere(np.array([-10, 0, 10, 30])), np.array([0.0, 0.25, 0.5, 1.0]))),
("Ergebnis ist float", lambda: erwarte(normiere(np.array([1, 2])).dtype.kind, "f")),
("konstant → Nullen ohne nan", lambda: erwarte(normiere(np.array([5, 5, 5])), np.zeros(3))),
("Original unverändert", lambda: _original_bleibt()),
''',
    r'''
def normiere(a):  # REF
    spanne = a.max() - a.min()
    if spanne == 0:
        return np.zeros(a.shape)
    return (a - a.min()) / spanne
''',
    [
        "Welche Formel bildet das Minimum auf 0 und das Maximum auf 1 ab? Was steht im Nenner, wenn alle Werte gleich sind?",
        "Rechnest du mit `a - a.min()`, entsteht ein **neues** Array, das Original bleibt unberührt. Der Nenner ist die Spannweite. Bei Spannweite 0 brauchst du einen Sonderfall.",
        "Spannweite berechnen → Sonderfall prüfen (Nullen in passender Form zurückgeben) → sonst Formel vektorisiert anwenden.",
    ],
    vor=r'''
def _original_bleibt():
    a = np.array([3.0, 1.0, 2.0])
    normiere(a)
    return erwarte(a, np.array([3.0, 1.0, 2.0]), "Original verändert –")
''',
))

A.append(Aufgabe(
    "T2", 6, "Negative Werte ersetzen – View oder Kopie?",
    "Verstehen, wann NumPy das Original verändert (Views), und gezielt Kopien erzeugen.",
    "Schreibe `ersetze_negative(a)`. Die Funktion gibt ein **neues** Array zurück, in dem alle negativen Werte durch `0` ersetzt sind. Das Original darf sich nicht ändern, und der dtype bleibt erhalten (int bleibt int). Die Funktion soll für 1D und 2D funktionieren.\n\nSag außerdem voraus: Welchen Wert hat `a[1]` nach diesem Code?\n```python\na = np.arange(5)\nb = a[1:3]\nb[0] = 99\n```",
    "- `ersetze_negative(np.array([-2, 3, -1, 0]))` → `array([0, 3, 0, 0])`",
    r'''
def ersetze_negative(a: np.ndarray) -> np.ndarray:
    """Neues Array, negative Werte → 0; Original bleibt unverändert."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_view = None  # TODO: Wert von a[1]
''',
    r'''
("1D", lambda: erwarte(ersetze_negative(np.array([-2, 3, -1, 0])), np.array([0, 3, 0, 0]))),
("2D", lambda: erwarte(ersetze_negative(np.array([[-1, 2], [3, -4]])), np.array([[0, 2], [3, 0]]))),
("Original unverändert", lambda: _original_unveraendert()),
("dtype bleibt int", lambda: erwarte(ersetze_negative(np.array([-1, 1])).dtype.kind, "i")),
("Vorhersage View", lambda: vorhersage(vorhersage_view, _view_wahrheit())),
''',
    r'''
def ersetze_negative(a):  # REF
    ergebnis = a.copy()
    ergebnis[ergebnis < 0] = 0
    return ergebnis


vorhersage_view = 99
''',
    [
        "Wenn du `b = a` schreibst und dann `b` änderst: Wie viele Arrays gibt es im Speicher?",
        "Zuweisung und Slicing erzeugen **keine** Kopie. Sie sind neue Namen beziehungsweise *Views* auf denselben Speicher. Eine echte Kopie entsteht mit `.copy()` oder durch Funktionen, die ein neues Array zurückgeben.",
        "Entweder: erst kopieren, dann in der Kopie per Maske ersetzen. Oder: eine Funktion nutzen, die abhängig von einer Bedingung ein neues Array baut.",
    ],
    vor=r'''
def _original_unveraendert():
    a = np.array([-5, 5, -5])
    ersetze_negative(a)
    return erwarte(a, np.array([-5, 5, -5]), "Original verändert –")


def _view_wahrheit():
    a = np.arange(5)
    b = a[1:3]
    b[0] = 99
    return int(a[1])
''',
))

A.append(Aufgabe(
    "T2", 7, "Debugging: Zeilen zentrieren (Broadcasting)",
    "Broadcasting-Regeln anwenden und einen Fehler finden, der bei quadratischen Matrizen **still** falsch rechnet.",
    "`zentriere_zeilen(m)` soll von **jeder Zeile** ihren **eigenen Mittelwert** abziehen. Danach hat jede Zeile den Mittelwert 0.\n\n1. Sag voraus, welchen Fehlertyp die fehlerhafte Version bei einer 2×3-Matrix wirft. Gib den Namen als String an.\n2. Erkläre dir selbst, warum sie bei einer 3×3-Matrix **keinen** Fehler wirft und trotzdem falsch rechnet.\n3. Repariere die Funktion.",
    "- `zentriere_zeilen(np.array([[1, 2, 3], [4, 5, 6]]))` → `[[-1, 0, 1], [-1, 0, 1]]`",
    r'''
def zentriere_zeilen(m: np.ndarray) -> np.ndarray:
    """Zieht von jeder Zeile ihren Mittelwert ab."""
    # TODO: Diese Version ist fehlerhaft. Repariere sie.
    return m - m.mean(axis=1)


vorhersage_fehlertyp = None  # TODO: z. B. "TypeError"
''',
    r'''
("2×3-Matrix", lambda: erwarte(zentriere_zeilen(np.array([[1, 2, 3], [4, 5, 6]])), np.array([[-1.0, 0, 1], [-1, 0, 1]]))),
("3×3-Matrix (stiller Fehler)", lambda: erwarte(zentriere_zeilen(np.array([[1, 2, 3], [10, 20, 30], [0, 0, 0]])), np.array([[-1.0, 0, 1], [-10, 0, 10], [0, 0, 0]]))),
("jede Zeile hat Mittel 0", lambda: erwarte(zentriere_zeilen(np.array([[2.0, 9, 4, 1], [7, 7, 7, 3]])).mean(axis=1), np.zeros(2))),
("Form bleibt erhalten", lambda: erwarte(zentriere_zeilen(np.ones((4, 2))).shape, (4, 2))),
("Vorhersage Fehlertyp", lambda: vorhersage(vorhersage_fehlertyp, _fehlertyp_der_buggy_version())),
''',
    r'''
def zentriere_zeilen(m):  # REF
    return m - m.mean(axis=1, keepdims=True)


vorhersage_fehlertyp = "ValueError"
''',
    [
        "Welche `shape` hat `m.mean(axis=1)` bei einer 2×3-Matrix? Wie wird diese Form neben `(2, 3)` ausgerichtet?",
        "Broadcasting vergleicht Formen **von rechts**: `(2, 3)` gegen `(2,)` heißt, 3 trifft auf 2, das passt nicht. Bei `(3, 3)` gegen `(3,)` passt es, aber der Vektor wird **pro Spalte** statt pro Zeile abgezogen.",
        "Sorge dafür, dass der Mittelwertvektor die Form `(zeilen, 1)` hat. Das geht mit einem Parameter von `mean` oder durch nachträgliches Umformen.",
    ],
    vor=r'''
def _fehlertyp_der_buggy_version():
    m = np.array([[1, 2, 3], [4, 5, 6]])
    try:
        m - m.mean(axis=1)
    except Exception as e:
        return type(e).__name__
    return "kein Fehler"
''',
))

A.append(Aufgabe(
    "T2", 8, "Abstandsmatrix ohne Schleifen",
    "Broadcasting gezielt einsetzen, um alle Paare auf einmal zu berechnen.",
    "Schreibe `abstaende(punkte)`. `punkte` ist ein Array der Form `(n, 2)` mit x/y-Koordinaten. Gib die `(n, n)`-Matrix der **euklidischen Abstände** zwischen allen Punktpaaren zurück, und zwar **ohne Python-Schleife**.",
    "`abstaende(np.array([[0, 0], [3, 4], [6, 8]]))` →\n```\n[[ 0.,  5., 10.],\n [ 5.,  0.,  5.],\n [10.,  5.,  0.]]\n```",
    r'''
def abstaende(punkte: np.ndarray) -> np.ndarray:
    """(n, n)-Matrix der euklidischen Abstände, ohne Schleife."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Beispiel 3 Punkte", lambda: erwarte(abstaende(np.array([[0, 0], [3, 4], [6, 8]])), np.array([[0.0, 5, 10], [5, 0, 5], [10, 5, 0]]))),
("Form (n, n)", lambda: erwarte(abstaende(np.zeros((4, 2))).shape, (4, 4))),
("symmetrisch, Diagonale 0", lambda: _symmetrisch()),
("ein Punkt → [[0.]]", lambda: erwarte(abstaende(np.array([[2, 3]])), np.array([[0.0]]))),
''',
    r'''
def abstaende(punkte):  # REF
    diff = punkte[:, np.newaxis, :] - punkte[np.newaxis, :, :]
    return np.sqrt((diff ** 2).sum(axis=2))
''',
    [
        "Welche Form müsste ein Array haben, das **für jedes Paar** (i, j) die Differenz der Koordinaten enthält?",
        "Fügst du mit `np.newaxis` oder `None` an verschiedenen Stellen eine Achse ein, wird `(n, 1, 2) - (1, n, 2)` per Broadcasting zu `(n, n, 2)`. Danach quadrieren, über die richtige Achse summieren, Wurzel ziehen.",
        "Schritt 1: Differenzen-Array `(n, n, 2)` per Broadcasting. Schritt 2: elementweise quadrieren. Schritt 3: über die letzte Achse summieren. Schritt 4: Wurzel.",
    ],
    vor=r'''
def _symmetrisch():
    rng = np.random.default_rng(0)
    d = abstaende(rng.random((6, 2)))
    return erwarte(d, d.T, "nicht symmetrisch –") and erwarte(np.diag(d), np.zeros(6), "Diagonale nicht 0 –")
''',
))

A.append(Aufgabe(
    "T2", 9, "Notenmatrix mit Lücken (Prüfungsniveau)",
    "Achsen, Masken und `nan`-Funktionen in einer Auswertung kombinieren.",
    "Zeilen = Studierende, Spalten = Module, `np.nan` = nicht geschrieben. Schreibe `noten_statistik(m)`. Die Funktion gibt ein Dict zurück:\n\n- `\"mittel_pro_modul\"`: Durchschnitt jeder Spalte **ohne** `nan`, auf 2 Nachkommastellen gerundet\n- `\"bester_student\"`: Zeilenindex mit dem **niedrigsten** Durchschnitt (ohne `nan`) als `int`\n- `\"bestanden_pro_modul\"`: Anzahl Noten `<= 4.0` pro Spalte (`nan` zählt nicht)",
    "Siehe Testdaten in der Prüfzelle. Erwartet: `mittel_pro_modul` → `[2.5, 3.23, 3.0]`, `bester_student` → `2`, `bestanden_pro_modul` → `[3, 3, 2]`",
    r'''
def noten_statistik(m: np.ndarray) -> dict:
    """Statistik einer Notenmatrix mit np.nan für fehlende Noten."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("mittel_pro_modul", lambda: erwarte(noten_statistik(_noten())["mittel_pro_modul"], np.array([2.5, 3.23, 3.0]))),
("bester_student", lambda: erwarte(int(noten_statistik(_noten())["bester_student"]), 2)),
("bestanden_pro_modul", lambda: erwarte(noten_statistik(_noten())["bestanden_pro_modul"], np.array([3, 3, 2]))),
("kein nan im Mittel", lambda: not np.isnan(noten_statistik(_noten())["mittel_pro_modul"]).any()),
("Matrix ohne Lücken", lambda: erwarte(noten_statistik(np.array([[1.0, 5.0], [2.0, 3.0]]))["bestanden_pro_modul"], np.array([2, 1]))),
("Original unverändert", lambda: _noten_unveraendert()),
''',
    r'''
def noten_statistik(m):  # REF
    return {
        "mittel_pro_modul": np.round(np.nanmean(m, axis=0), 2),
        "bester_student": int(np.argmin(np.nanmean(m, axis=1))),
        "bestanden_pro_modul": (m <= 4.0).sum(axis=0),
    }
''',
    [
        "Was ergibt `np.mean` über eine Spalte, die ein `nan` enthält? Und was ergibt `np.nan <= 4.0`?",
        "Für fehlende Werte gibt es `nan`-sichere Varianten (`np.nanmean` …). Vergleiche mit `nan` sind immer `False`. Das kannst du beim Zählen ausnutzen. `argmin` liefert die **Position** des Minimums.",
        "Drei unabhängige Ausdrücke, je einer pro Schlüssel. Achte bei jedem auf die richtige Achse: pro Modul ist eine andere Richtung als pro Student.",
    ],
    vor=r'''
def _noten():
    return np.array([
        [1.3, 2.0, np.nan],
        [5.0, 3.7, 2.3],
        [1.0, np.nan, 1.7],
        [2.7, 4.0, 5.0],
    ])


def _noten_unveraendert():
    m = _noten()
    noten_statistik(m)
    return erwarte(m, _noten())
''',
))

A.append(Aufgabe(
    "T2", 10, "Transfer: Conways Game of Life",
    "Ein unbekanntes Regelwerk vektorisiert umsetzen, mit Nachbarschaften über verschobene Slices.",
    "Ein Gitter aus 0 (tot) und 1 (lebendig). Für jede Zelle zählt man die 8 Nachbarn. **Außerhalb des Gitters ist alles tot**, es gibt kein Umlaufen am Rand. Regeln für den nächsten Schritt:\n\n- Eine lebende Zelle mit 2 oder 3 lebenden Nachbarn bleibt am Leben, sonst stirbt sie.\n- Eine tote Zelle mit genau 3 lebenden Nachbarn wird lebendig.\n\nSchreibe `lebensschritt(gitter)`. Die Funktion gibt das **neue** Gitter (int, gleiche Form) zurück. Das Original bleibt unverändert. Versuche, ohne Schleife über einzelne Zellen auszukommen.",
    "„Blinker“: Eine waagerechte Dreierreihe in der Mitte eines 5×5-Gitters wird zu einer senkrechten Dreierreihe und umgekehrt.",
    r'''
def lebensschritt(gitter: np.ndarray) -> np.ndarray:
    """Ein Schritt in Conways Game of Life, Rand = tot."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Blinker waagerecht → senkrecht", lambda: erwarte(lebensschritt(_blinker()), _blinker().T)),
("Blinker zurück", lambda: erwarte(lebensschritt(lebensschritt(_blinker())), _blinker())),
("Block bleibt stabil", lambda: erwarte(lebensschritt(_block()), _block())),
("leeres Gitter bleibt leer", lambda: erwarte(lebensschritt(np.zeros((4, 4), dtype=int)), np.zeros((4, 4), dtype=int))),
("Ecke: kein Umlaufen", lambda: erwarte(lebensschritt(_ecke()), _ecke_danach())),
("Gleiter wandert diagonal", lambda: _gleiter_test()),
("Original unverändert", lambda: _gitter_unveraendert()),
''',
    r'''
def lebensschritt(gitter):  # REF
    g = np.asarray(gitter)
    z, s = g.shape
    p = np.pad(g, 1)
    nachbarn = sum(
        p[1 + dy:z + 1 + dy, 1 + dx:s + 1 + dx]
        for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy, dx) != (0, 0)
    )
    return ((nachbarn == 3) | ((g == 1) & (nachbarn == 2))).astype(int)
''',
    [
        "Wie bekommst du für **alle** Zellen gleichzeitig „den Nachbarn links“? Was passiert dabei am Rand?",
        "Verschiebst du das ganze Gitter um eine Position, liegt jeder Nachbar genau über seiner Zelle. Die 8 Verschiebungen aufsummiert ergeben die Nachbarzahl. Ein mit Nullen **aufgefüllter Rand** (`np.pad`) sorgt für „außen tot“. `np.roll` würde dagegen umlaufen!",
        "1) Rand mit Nullen auffüllen. 2) 8 verschobene Ausschnitte in Originalgröße aufsummieren. 3) Die beiden Regeln als boolesche Ausdrücke mit `&` und `|` kombinieren. 4) In int umwandeln.",
    ],
    vor=r'''
def _blinker():
    g = np.zeros((5, 5), dtype=int)
    g[2, 1:4] = 1
    return g


def _block():
    g = np.zeros((4, 4), dtype=int)
    g[1:3, 1:3] = 1
    return g


def _ecke():
    g = np.zeros((4, 4), dtype=int)
    g[0, 0] = g[0, 1] = g[1, 0] = 1
    return g


def _ecke_danach():
    g = _ecke()
    g[1, 1] = 1
    return g


def _gleiter_test():
    g = np.zeros((8, 8), dtype=int)
    g[1, 2] = g[2, 3] = g[3, 1] = g[3, 2] = g[3, 3] = 1
    h = g
    for _ in range(4):
        h = lebensschritt(h)
    return erwarte(h, np.roll(np.roll(g, 1, axis=0), 1, axis=1))


def _gitter_unveraendert():
    g = _blinker()
    lebensschritt(g)
    return erwarte(g, _blinker())
''',
))
