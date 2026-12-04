from core import Aufgabe

THEORIE = r'''
## Thema 1 – Standardbibliotheken: `import`, pip, `os`, `datetime`, `time`, `random`

**Kurz und knapp (Sitzung 6, Intermediate Python 3):**

- `import modul` / `from modul import name` / `import modul as alias`. **pip** installiert Pakete von außen im Terminal (`pip install paket`), nicht im Python-Code.
- `os`: Dateisystem → `os.listdir`, `os.path.join`, `os.path.isfile`, `os.path.getmtime`, `os.getcwd`.
- `datetime`: `date`, `datetime`, `timedelta`. Rechnen mit `-` und `+`. Text ↔ Datum mit `strftime` (f = *format*) und `strptime` (p = *parse*). `weekday()`: Montag = 0, `isoweekday()`: Montag = 1.
- `time`: `time.time()` (Wanduhr), `time.perf_counter()` (Zeitmessung), `time.sleep(s)`.
- `random`: `randint(a, b)` (**inklusive b**), `randrange`, `choice`, `sample`, `shuffle` (**in place**). Mit `random.Random(seed)` bekommst du einen eigenen, reproduzierbaren Generator.

> Vorgehen bei jeder Aufgabe: **erst vorhersagen, dann programmieren, dann prüfen.**
'''

A = []

A.append(Aufgabe(
    "T1", 1, "Tage bis zum Test",
    "Datumsdifferenzen mit `date` berechnen und den Ergebnistyp verstehen.",
    "Schreibe `tage_bis(start, ziel)`. Die Funktion gibt die Anzahl Tage von `start` bis `ziel` als **`int`** zurück. Liegt `ziel` vor `start`, ist das Ergebnis negativ.",
    "- `tage_bis(date(2026, 12, 4), date(2026, 12, 7))` → `3`\n- `tage_bis(date(2026, 12, 7), date(2026, 12, 4))` → `-3`",
    r'''
def tage_bis(start: date, ziel: date) -> int:
    """Anzahl Tage von start bis ziel (negativ, falls ziel vor start liegt)."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("04.12. → 07.12. = 3 Tage", lambda: erwarte(tage_bis(date(2026, 12, 4), date(2026, 12, 7)), 3)),
("Rückgabetyp ist int (nicht timedelta)", lambda: erwarte(type(tage_bis(date(2026, 1, 1), date(2026, 1, 2))), int)),
("über die Jahresgrenze", lambda: erwarte(tage_bis(date(2026, 12, 31), date(2027, 1, 1)), 1)),
("Schaltjahr 2028", lambda: erwarte(tage_bis(date(2028, 2, 28), date(2028, 3, 1)), 2)),
("negativ für Vergangenheit", lambda: erwarte(tage_bis(date(2026, 12, 7), date(2026, 12, 4)), -3)),
("gleicher Tag → 0", lambda: erwarte(tage_bis(date(2026, 5, 5), date(2026, 5, 5)), 0)),
''',
    r'''
def tage_bis(start, ziel):  # REF
    return (ziel - start).days
''',
    [
        "Welchen **Typ** hat das Ergebnis, wenn du zwei `date`-Objekte voneinander abziehst? Probiere es in einer Extrazelle aus.",
        "Eine Differenz zweier Zeitpunkte ist eine **Zeitspanne** (`timedelta`), keine Zahl. Eine Zeitspanne speichert ihre Länge in Attributen.",
        "Rechne in der richtigen Reihenfolge (was minus was ergibt ein positives Ergebnis für die Zukunft?) und hol dir aus der Zeitspanne den Teil mit den ganzen Tagen.",
    ],
))

A.append(Aufgabe(
    "T1", 2, "Würfeln mit eigenem Zufallsgenerator",
    "`random` reproduzierbar einsetzen und die Grenzen von `randint` kennen.",
    "Schreibe `wuerfeln(n, rng)`. Die Funktion gibt eine **Liste** mit `n` Würfelwürfen (1–6) zurück. Benutze dafür **nur** den übergebenen Generator `rng` (ein `random.Random`-Objekt), nicht das globale `random`.",
    "- `len(wuerfeln(10, random.Random(1)))` → `10`\n- zweimal `wuerfeln(20, random.Random(42))` → identische Listen\n- `wuerfeln(0, random.Random(1))` → `[]`",
    r'''
def wuerfeln(n: int, rng: random.Random) -> list[int]:
    """n Würfe eines sechsseitigen Würfels mit dem Generator rng."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("Länge n", lambda: erwarte(len(wuerfeln(10, random.Random(1))), 10)),
("Rückgabe ist eine list", lambda: erwarte(type(wuerfeln(3, random.Random(1))), list)),
("nur Werte 1..6", lambda: all(1 <= w <= 6 for w in wuerfeln(500, random.Random(2)))),
("alle Augenzahlen kommen vor (500 Würfe)", lambda: erwarte(set(wuerfeln(500, random.Random(3))), {1, 2, 3, 4, 5, 6})),
("gleicher Seed → gleiche Würfe", lambda: wuerfeln(20, random.Random(42)) == wuerfeln(20, random.Random(42))),
("nutzt rng, nicht das globale random", lambda: _unabhaengig_vom_globalen_seed()),
("n = 0 → []", lambda: erwarte(wuerfeln(0, random.Random(1)), [])),
''',
    r'''
def wuerfeln(n, rng):  # REF
    return [rng.randint(1, 6) for _ in range(n)]
''',
    [
        "Was ist der Unterschied zwischen `random.randint(...)` und `rng.randint(...)`, wenn `rng = random.Random(42)` ist?",
        "`randint(a, b)` schließt **beide** Grenzen ein, `randrange(a, b)` schließt `b` aus, wie `range`. Ein eigener Generator hat seinen eigenen Zustand, unabhängig vom globalen Seed.",
        "Du brauchst `n`-mal dieselbe Aktion, gesammelt in einer Liste. Eine Schleife oder Comprehension über `range(n)`, darin eine Methode **des übergebenen Objekts**.",
    ],
    vor=r'''
def _unabhaengig_vom_globalen_seed():
    random.seed(0)
    a = wuerfeln(20, random.Random(5))
    random.seed(999)
    b = wuerfeln(20, random.Random(5))
    return erwarte(a, b, "Ergebnis hängt vom globalen Seed ab –")
''',
))

A.append(Aufgabe(
    "T1", 3, "Stoppuhr für Funktionen",
    "Mit `time` Laufzeiten messen und Funktionen als Argumente übergeben.",
    "Schreibe `messe_zeit(funktion, *args)`. Die Funktion ruft `funktion(*args)` auf und gibt das Tupel `(ergebnis, sekunden)` zurück, wobei `sekunden` ein `float` ist. Nimm die passende Uhr aus dem Modul `time`.\n\nSag außerdem voraus: In welcher Einheit liefert `time.perf_counter()` seinen Wert? Antworte mit `\"s\"`, `\"ms\"` oder `\"ns\"`.",
    "- `messe_zeit(sum, [1, 2, 3])` → `(6, 0.0000…)`\n- `messe_zeit(pow, 2, 10)[0]` → `1024`\n- `messe_zeit(time.sleep, 0.05)[1]` → ungefähr `0.05`",
    r'''
def messe_zeit(funktion, *args):
    """Gibt (ergebnis, dauer_in_sekunden) zurück."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_einheit = None  # TODO: "s", "ms" oder "ns"
''',
    r'''
("Ergebnis wird durchgereicht", lambda: erwarte(messe_zeit(sum, [1, 2, 3])[0], 6)),
("Tupel mit 2 Elementen", lambda: erwarte((type(messe_zeit(len, "abc")), len(messe_zeit(len, "abc"))), (tuple, 2))),
("Dauer ist float ≥ 0", lambda: isinstance(messe_zeit(len, "abc")[1], float) and messe_zeit(len, "abc")[1] >= 0),
("misst wirklich (sleep 0.05 s)", lambda: messe_zeit(time.sleep, 0.05)[1] >= 0.04),
("mehrere Argumente", lambda: erwarte(messe_zeit(pow, 2, 10)[0], 1024)),
("Vorhersage Einheit", lambda: vorhersage(vorhersage_einheit, "s")),
''',
    r'''
def messe_zeit(funktion, *args):  # REF
    start = time.perf_counter()
    ergebnis = funktion(*args)
    return ergebnis, time.perf_counter() - start


vorhersage_einheit = "s"
''',
    [
        "Was musst du dir **vor** und **nach** dem Aufruf merken, damit du eine Dauer berechnen kannst?",
        "`time.time()` ist die Wanduhr und kann springen, zum Beispiel bei einer Zeitumstellung. `time.perf_counter()` ist für Zeitmessungen gedacht. Nur die **Differenz** zweier Werte hat eine Bedeutung.",
        "Drei Schritte: Startwert nehmen, die Funktion mit den entpackten Argumenten aufrufen, Differenz bilden. Gib beides als Tupel zurück.",
    ],
))

A.append(Aufgabe(
    "T1", 4, "Dateien nach Endung finden",
    "Mit `os` Verzeichnisse auslesen und zwischen Dateien und Ordnern unterscheiden.",
    "Schreibe `dateien_mit_endung(ordner, endung)`. Die Funktion gibt eine **alphabetisch sortierte** Liste der **Dateinamen** (ohne Pfad) im `ordner` zurück, deren Name auf `endung` endet. Groß- und Kleinschreibung spielt dabei keine Rolle. **Unterordner** werden ignoriert, auch wenn ihr Name passt. Existiert der Ordner nicht, soll der Fehler des Betriebssystems (`FileNotFoundError`) einfach durchgereicht werden.",
    "Ordner mit `b.txt`, `a.TXT`, `notiz.md`, `daten.csv` und einem Unterordner `ordner.txt/`:\n\n- `dateien_mit_endung(d, \".txt\")` → `['a.TXT', 'b.txt']`\n- `dateien_mit_endung(d, \".pdf\")` → `[]`",
    r'''
def dateien_mit_endung(ordner: str, endung: str) -> list[str]:
    """Sortierte Dateinamen im ordner mit der gegebenen Endung."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("findet .txt (Groß/Klein egal), sortiert", lambda: _mit_testordner(lambda d: erwarte(dateien_mit_endung(d, ".txt"), ["a.TXT", "b.txt"]))),
("Ordner werden ignoriert", lambda: _mit_testordner(lambda d: "ordner.txt" not in dateien_mit_endung(d, ".txt"))),
("nur Namen, keine Pfade", lambda: _mit_testordner(lambda d: erwarte(dateien_mit_endung(d, ".md"), ["notiz.md"]))),
("keine Treffer → []", lambda: _mit_testordner(lambda d: erwarte(dateien_mit_endung(d, ".pdf"), []))),
("fehlender Ordner → FileNotFoundError", lambda: wirft(FileNotFoundError, dateien_mit_endung, "/gibt/es/nicht", ".txt")),
''',
    r'''
def dateien_mit_endung(ordner, endung):  # REF
    treffer = []
    for name in os.listdir(ordner):
        pfad = os.path.join(ordner, name)
        if os.path.isfile(pfad) and name.lower().endswith(endung.lower()):
            treffer.append(name)
    return sorted(treffer)
''',
    [
        "`os.listdir` liefert nur Namen. Was brauchst du zusätzlich, um zu prüfen, ob ein Name eine Datei oder ein Ordner ist?",
        "Prüffunktionen wie `os.path.isfile` brauchen einen **Pfad**, keinen bloßen Namen. Pfade baust du betriebssystemunabhängig mit `os.path.join`. Groß/Klein-unabhängig vergleichst du, indem du beide Seiten gleich normalisierst.",
        "Schleife über die Namen. Pro Name zwei Bedingungen: Ist es eine Datei, und passt die Endung (beide Seiten normalisiert)? Treffer sammeln und am Ende sortiert zurückgeben.",
    ],
    vor=r'''
def _mit_testordner(pruef):
    with tempfile.TemporaryDirectory() as d:
        for name in ["b.txt", "a.TXT", "notiz.md", "daten.csv"]:
            with open(os.path.join(d, name), "w") as f:
                f.write("x")
        os.mkdir(os.path.join(d, "ordner.txt"))
        return pruef(d)
''',
))

A.append(Aufgabe(
    "T1", 5, "Der nächste Montag",
    "`weekday()` richtig deuten und Randfälle bei Datumsrechnung abfangen.",
    "Schreibe `naechster_wochentag(d, wochentag)`. Die Funktion gibt das **nächste** Datum **nach** `d` zurück, das auf `wochentag` fällt (0 = Montag … 6 = Sonntag). Ist `d` selbst schon dieser Wochentag, gilt der Tag eine Woche später. Werte außerhalb 0–6 lösen einen `ValueError` aus.\n\nSag außerdem voraus: Was liefert `date(2026, 12, 7).weekday()`? Der 07.12.2026 ist ein Montag.",
    "- `naechster_wochentag(date(2026, 12, 4), 0)` → `date(2026, 12, 7)` (Fr → Mo)\n- `naechster_wochentag(date(2026, 12, 7), 0)` → `date(2026, 12, 14)`\n- `naechster_wochentag(date(2026, 12, 30), 4)` → `date(2027, 1, 1)`",
    r'''
def naechster_wochentag(d: date, wochentag: int) -> date:
    """Nächstes Datum strikt nach d mit dem gegebenen Wochentag (0=Mo .. 6=So)."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_weekday = None  # TODO: Zahl
''',
    r'''
("Fr 04.12. → Mo 07.12.", lambda: erwarte(naechster_wochentag(date(2026, 12, 4), 0), date(2026, 12, 7))),
("gleicher Wochentag → +7 Tage", lambda: erwarte(naechster_wochentag(date(2026, 12, 7), 0), date(2026, 12, 14))),
("über die Jahresgrenze", lambda: erwarte(naechster_wochentag(date(2026, 12, 30), 4), date(2027, 1, 1))),
("Sonntag = 6", lambda: erwarte(naechster_wochentag(date(2026, 12, 4), 6), date(2026, 12, 6))),
("Wochentag 7 → ValueError", lambda: wirft(ValueError, naechster_wochentag, date(2026, 12, 4), 7)),
("Wochentag -1 → ValueError", lambda: wirft(ValueError, naechster_wochentag, date(2026, 12, 4), -1)),
("Vorhersage weekday()", lambda: vorhersage(vorhersage_weekday, date(2026, 12, 7).weekday())),
''',
    r'''
def naechster_wochentag(d, wochentag):  # REF
    if not 0 <= wochentag <= 6:
        raise ValueError("wochentag muss zwischen 0 und 6 liegen")
    abstand = (wochentag - d.weekday()) % 7 or 7
    return d + timedelta(days=abstand)


vorhersage_weekday = 0
''',
    [
        "Wie viele Tage liegen zwischen Freitag (4) und Montag (0)? Und zwischen Montag und Montag? Was passiert mit einer negativen Differenz?",
        "Wochentage sind eine **zyklische** Größe. Mit dem Modulo-Operator `% 7` bildest du jede Differenz auf 0–6 ab. Der Sonderfall 0 („heute“) passt nicht zu „strikt danach“.",
        "Erst die Eingabe prüfen. Dann den Abstand in Tagen bestimmen (Modulo, Sonderfall 0 umwandeln) und eine passende Zeitspanne auf `d` addieren.",
    ],
))

A.append(Aufgabe(
    "T1", 6, "Losziehung ohne Zurücklegen",
    "`sample` und `shuffle` unterscheiden: Rückgabewert gegenüber In-place-Änderung.",
    "Schreibe `ziehe_ohne_zuruecklegen(namen, k, rng)`. Die Funktion gibt `k` **verschiedene** Elemente aus `namen` als Liste zurück. Die übergebene Liste darf dabei **nicht verändert** werden. Ist `k` größer als die Liste, soll ein `ValueError` entstehen. Benutze nur `rng`.\n\nSag außerdem voraus: Welchen **Typnamen** hat der Rückgabewert von `random.shuffle(liste)`? Antworte als String, zum Beispiel `\"list\"`.",
    "- `ziehe_ohne_zuruecklegen([\"Anna\", \"Ben\", \"Cem\", \"Dana\", \"Emil\"], 3, random.Random(1))` → 3 verschiedene Namen\n- `ziehe_ohne_zuruecklegen([\"A\"], 2, random.Random(1))` → `ValueError`",
    r'''
def ziehe_ohne_zuruecklegen(namen: list, k: int, rng: random.Random) -> list:
    """k verschiedene Elemente aus namen ziehen, ohne namen zu verändern."""
    # TODO: deine Lösung
    raise NotImplementedError


vorhersage_shuffle_typ = None  # TODO: Typname als String
''',
    r'''
("k Elemente", lambda: erwarte(len(ziehe_ohne_zuruecklegen(_namen(), 3, random.Random(1))), 3)),
("keine Duplikate", lambda: erwarte(len(set(ziehe_ohne_zuruecklegen(_namen(), 5, random.Random(2)))), 5)),
("nur Elemente aus der Liste", lambda: set(ziehe_ohne_zuruecklegen(_namen(), 4, random.Random(3))) <= set(_namen())),
("Eingabeliste bleibt unverändert", lambda: _eingabe_unveraendert()),
("gleicher Seed → gleiches Ergebnis", lambda: ziehe_ohne_zuruecklegen(_namen(), 3, random.Random(9)) == ziehe_ohne_zuruecklegen(_namen(), 3, random.Random(9))),
("k = 0 → []", lambda: erwarte(ziehe_ohne_zuruecklegen(_namen(), 0, random.Random(1)), [])),
("k > len → ValueError", lambda: wirft(ValueError, ziehe_ohne_zuruecklegen, ["A"], 2, random.Random(1))),
("Vorhersage shuffle", lambda: vorhersage(vorhersage_shuffle_typ, type(random.shuffle([1, 2])).__name__)),
''',
    r'''
def ziehe_ohne_zuruecklegen(namen, k, rng):  # REF
    return rng.sample(namen, k)


vorhersage_shuffle_typ = "NoneType"
''',
    [
        "Was gibt `liste.sort()` zurück, was `sorted(liste)`? Gilt dasselbe Muster für die Funktionen in `random`?",
        "Funktionen, die **in place** arbeiten, geben in Python per Konvention `None` zurück. Für „k verschiedene ohne Zurücklegen“ gibt es eine eigene Methode, die eine **neue** Liste liefert.",
        "Ein einziger Methodenaufruf auf `rng` genügt, wenn du die richtige Methode wählst. Den `ValueError` musst du dann vielleicht gar nicht selbst auslösen. Prüfe das.",
    ],
    vor=r'''
def _namen():
    return ["Anna", "Ben", "Cem", "Dana", "Emil"]


def _eingabe_unveraendert():
    namen = _namen()
    ziehe_ohne_zuruecklegen(namen, 3, random.Random(1))
    return erwarte(namen, _namen(), "Liste wurde verändert –")
''',
))

A.append(Aufgabe(
    "T1", 7, "Debugging: Alter berechnen",
    "Einen typischen Denkfehler bei Datumsrechnung finden: Jahre sind nicht 365 Tage lang.",
    "Die Funktion `alter_in_jahren` unten soll das Alter in **vollen Jahren** am Stichtag berechnen. Sie liefert aber manchmal falsche Werte.\n\n1. Sag zuerst voraus, was die **fehlerhafte** Version für `geburt=date(2000, 3, 1)` und `stichtag=date(2020, 2, 28)` liefert. Rechne von Hand.\n2. Finde den Denkfehler und schreibe die Funktion so um, dass sie für jeden Stichtag stimmt.",
    "- `alter_in_jahren(date(2000, 3, 1), date(2020, 2, 28))` → `19`\n- `alter_in_jahren(date(2000, 3, 1), date(2020, 3, 1))` → `20`",
    r'''
def alter_in_jahren(geburt: date, stichtag: date) -> int:
    """Alter in vollen Jahren am Stichtag."""
    # TODO: Diese Version ist fehlerhaft. Repariere sie.
    return (stichtag - geburt).days // 365


vorhersage_falsch = None  # TODO: Was liefert die FEHLERHAFTE Version für 01.03.2000 / 28.02.2020?
''',
    r'''
("Geburtstag im Jahr noch nicht erreicht", lambda: erwarte(alter_in_jahren(date(2000, 3, 1), date(2020, 2, 28)), 19)),
("genau am Geburtstag", lambda: erwarte(alter_in_jahren(date(2000, 3, 1), date(2020, 3, 1)), 20)),
("Tag vor dem Geburtstag", lambda: erwarte(alter_in_jahren(date(2005, 12, 8), date(2026, 12, 7)), 20)),
("Tag nach dem Geburtstag", lambda: erwarte(alter_in_jahren(date(2005, 12, 6), date(2026, 12, 7)), 21)),
("am Tag der Geburt → 0", lambda: erwarte(alter_in_jahren(date(2026, 12, 7), date(2026, 12, 7)), 0)),
("Vorhersage der fehlerhaften Version", lambda: vorhersage(vorhersage_falsch, (date(2020, 2, 28) - date(2000, 3, 1)).days // 365)),
''',
    r'''
def alter_in_jahren(geburt, stichtag):  # REF
    jahre = stichtag.year - geburt.year
    if (stichtag.month, stichtag.day) < (geburt.month, geburt.day):
        jahre -= 1
    return jahre


vorhersage_falsch = 20
''',
    [
        "Wie viele Tage hat ein Jahr **wirklich**? Was passiert mit dem Fehler über 20 Jahre mit 5 Schaltjahren?",
        "Das Alter hängt nicht an einer Tageszahl, sondern am **Kalender**: Jahre zählen, dann prüfen, ob der Geburtstag in diesem Jahr schon war. Tupel lassen sich lexikographisch vergleichen.",
        "Beginne mit der Differenz der Jahreszahlen. Korrigiere um 1, wenn (Monat, Tag) des Stichtags vor (Monat, Tag) der Geburt liegt.",
    ],
))

A.append(Aufgabe(
    "T1", 8, "Die zuletzt geänderte Datei",
    "`os` und `datetime` kombinieren: Zeitstempel des Dateisystems in Datumsobjekte umwandeln.",
    "Schreibe `neueste_datei(ordner)`. Die Funktion gibt für die zuletzt geänderte **Datei** (nicht Ordner) im `ordner` das Tupel `(name, zeitpunkt)` zurück, wobei `zeitpunkt` ein `datetime` ist. Gibt es keine Datei, ist das Ergebnis `None`.",
    "Ordner mit `alt.txt` (mtime 1000), `mittel.txt` (2000), `neu.txt` (3000):\n\n- `neueste_datei(d)` → `('neu.txt', datetime.fromtimestamp(3000))`\n- leerer Ordner → `None`",
    r'''
def neueste_datei(ordner: str):
    """(name, datetime) der zuletzt geänderten Datei oder None."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("findet die neueste Datei", lambda: _ordner_mit_zeiten({"alt.txt": 1000, "neu.txt": 3000, "mittel.txt": 2000}, lambda d: erwarte(neueste_datei(d), ("neu.txt", datetime.fromtimestamp(3000))))),
("Zeitpunkt ist ein datetime", lambda: _ordner_mit_zeiten({"a.txt": 5000}, lambda d: erwarte(type(neueste_datei(d)[1]), datetime))),
("Unterordner zählen nicht", lambda: _ordner_mit_zeiten({"a.txt": 1000, "ganz_neu/": 9000}, lambda d: erwarte(neueste_datei(d)[0], "a.txt"))),
("leerer Ordner → None", lambda: _ordner_mit_zeiten({}, lambda d: neueste_datei(d) is None)),
("nur Ordner → None", lambda: _ordner_mit_zeiten({"x/": 5}, lambda d: neueste_datei(d) is None)),
''',
    r'''
def neueste_datei(ordner):  # REF
    beste = None
    for name in os.listdir(ordner):
        pfad = os.path.join(ordner, name)
        if os.path.isfile(pfad):
            t = os.path.getmtime(pfad)
            if beste is None or t > beste[1]:
                beste = (name, t)
    if beste is None:
        return None
    return beste[0], datetime.fromtimestamp(beste[1])
''',
    [
        "In welcher Form liefert das Dateisystem den Änderungszeitpunkt: als Datum, als Text oder als Zahl?",
        "`os.path.getmtime` gibt einen **Unix-Zeitstempel** zurück (Sekunden seit 1970). Zum Vergleichen eignet sich die Zahl. Für die Rückgabe wandelt `datetime.fromtimestamp` sie um.",
        "Merke dir beim Durchlaufen den bisher besten Kandidaten (Name + Zahl) und starte mit „noch keiner“. Erst ganz am Ende umwandeln oder `None` zurückgeben.",
    ],
    vor=r'''
def _ordner_mit_zeiten(zeiten, pruef):
    with tempfile.TemporaryDirectory() as d:
        for name, t in zeiten.items():
            pfad = os.path.join(d, name.rstrip("/"))
            if name.endswith("/"):
                os.mkdir(pfad)
            else:
                with open(pfad, "w") as f:
                    f.write("x")
            os.utime(pfad, (t, t))
        return pruef(d)
''',
))

A.append(Aufgabe(
    "T1", 9, "Logdatei auswerten (Prüfungsniveau)",
    "Text mit `strptime` parsen, Fehler robust abfangen und Zeitspannen berechnen.",
    "Schreibe `log_zusammenfassung(zeilen)`. Jede Zeile hat das Format `\"JJJJ-MM-TT HH:MM:SS LEVEL Nachricht mit Leerzeichen\"`. Die Zeilen sind **nicht sortiert**. Gib ein Dict mit drei Schlüsseln zurück:\n\n- `\"anzahl\"`: Dict Level → Anzahl gültiger Zeilen\n- `\"dauer\"`: `timedelta` zwischen frühestem und spätestem gültigen Zeitpunkt (`timedelta(0)`, wenn es weniger als zwei gültige Zeilen gibt)\n- `\"fehlerhaft\"`: Anzahl der Zeilen, die zu wenige Teile oder ein ungültiges Datum haben",
    "```\nlog = [\"2026-12-07 09:45:12 INFO Test beginnt\",\n       \"2026-12-07 09:50:00 WARNING Raum zu warm\",\n       \"kaputte Zeile\",\n       \"2026-13-07 10:00:00 INFO Monat 13\",\n       \"2026-12-07 12:59:59 INFO Abgabe\"]\n```\n→ `{\"anzahl\": {\"INFO\": 2, \"WARNING\": 1}, \"dauer\": timedelta(hours=3, minutes=14, seconds=47), \"fehlerhaft\": 2}`",
    r'''
def log_zusammenfassung(zeilen: list[str]) -> dict:
    """Zählt Level, misst die Dauer und zählt fehlerhafte Zeilen."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("zählt Level", lambda: erwarte(log_zusammenfassung(_log())["anzahl"], {"INFO": 2, "WARNING": 1, "ERROR": 2})),
("Dauer frühestes → spätestes (unsortiert!)", lambda: erwarte(log_zusammenfassung(_log())["dauer"], timedelta(hours=3, minutes=14, seconds=47))),
("fehlerhafte Zeilen gezählt", lambda: erwarte(log_zusammenfassung(_log())["fehlerhaft"], 2)),
("leere Eingabe", lambda: erwarte(log_zusammenfassung([]), {"anzahl": {}, "dauer": timedelta(0), "fehlerhaft": 0})),
("eine gültige Zeile → Dauer 0", lambda: erwarte(log_zusammenfassung(["2026-12-07 10:00:00 INFO x"])["dauer"], timedelta(0))),
("Eingabeliste bleibt unverändert", lambda: _log_unveraendert()),
''',
    r'''
def log_zusammenfassung(zeilen):  # REF
    anzahl, zeiten, fehlerhaft = {}, [], 0
    for zeile in zeilen:
        teile = zeile.split(" ", 3)
        if len(teile) < 3:
            fehlerhaft += 1
            continue
        try:
            zeitpunkt = datetime.strptime(teile[0] + " " + teile[1], "%Y-%m-%d %H:%M:%S")
        except ValueError:
            fehlerhaft += 1
            continue
        anzahl[teile[2]] = anzahl.get(teile[2], 0) + 1
        zeiten.append(zeitpunkt)
    dauer = max(zeiten) - min(zeiten) if zeiten else timedelta(0)
    return {"anzahl": anzahl, "dauer": dauer, "fehlerhaft": fehlerhaft}
''',
    [
        "Welche Teile einer Zeile brauchst du, und wie trennst du sie, ohne die Nachricht (mit Leerzeichen) zu zerstückeln? Was passiert bei Monat 13?",
        "`datetime.strptime(text, format)` wirft bei ungültigen Daten einen `ValueError`. Das ist dein Signal für „fehlerhaft“ (EAFP: *try* statt vorher prüfen). `str.split` hat einen Parameter `maxsplit`.",
        "Eine Schleife mit drei Sammelbehältern: Zähl-Dict, Liste gültiger Zeitpunkte, Fehlerzähler. Pro Zeile: zerlegen → Länge prüfen → parsen in `try` → zählen. Am Ende `min`/`max` (Leerfall beachten).",
    ],
    vor=r'''
def _log():
    return [
        "2026-12-07 09:45:12 INFO Test beginnt",
        "2026-12-07 09:50:00 WARNING Raum zu warm",
        "2026-12-07 09:46:30 ERROR Stift leer",
        "kaputte Zeile",
        "2026-13-07 10:00:00 INFO Monat 13 gibt es nicht",
        "2026-12-07 12:59:59 INFO Abgabe",
        "2026-12-07 11:00:00 ERROR Blatt fehlt",
    ]


def _log_unveraendert():
    log = _log()
    log_zusammenfassung(log)
    return erwarte(log, _log())
''',
))

A.append(Aufgabe(
    "T1", 10, "Transfer: Das Geburtstagsparadoxon",
    "Mit `random` eine Wahrscheinlichkeit durch Simulation schätzen (Monte-Carlo) und Randfälle logisch begründen.",
    "Wie wahrscheinlich ist es, dass in einer Gruppe von `personen` Menschen mindestens zwei am selben Tag Geburtstag haben (365 Tage, gleichverteilt)? Schreibe `geburtstags_wahrscheinlichkeit(personen, versuche, rng)`. Die Funktion schätzt diese Wahrscheinlichkeit, indem sie `versuche` zufällige Gruppen simuliert, und gibt den Anteil der Gruppen mit einem doppelten Geburtstag als `float` zurück. `versuche <= 0` löst einen `ValueError` aus.",
    "- `geburtstags_wahrscheinlichkeit(23, 20000, random.Random(1))` → ungefähr `0.507`\n- 1 Person → `0.0`\n- 366 Personen → `1.0` (warum garantiert?)",
    r'''
def geburtstags_wahrscheinlichkeit(personen: int, versuche: int, rng: random.Random) -> float:
    """Schätzt P(mindestens ein doppelter Geburtstag) per Simulation."""
    # TODO: deine Lösung
    raise NotImplementedError
''',
    r'''
("23 Personen ≈ 50,7 %", lambda: abs(geburtstags_wahrscheinlichkeit(23, 20000, random.Random(1)) - 0.507) < 0.02),
("50 Personen ≈ 97 %", lambda: abs(geburtstags_wahrscheinlichkeit(50, 5000, random.Random(2)) - 0.970) < 0.02),
("1 Person → 0.0", lambda: erwarte(geburtstags_wahrscheinlichkeit(1, 100, random.Random(1)), 0.0)),
("366 Personen → 1.0", lambda: erwarte(geburtstags_wahrscheinlichkeit(366, 50, random.Random(1)), 1.0)),
("Ergebnis ist float", lambda: erwarte(type(geburtstags_wahrscheinlichkeit(10, 10, random.Random(1))), float)),
("reproduzierbar", lambda: geburtstags_wahrscheinlichkeit(30, 1000, random.Random(7)) == geburtstags_wahrscheinlichkeit(30, 1000, random.Random(7))),
("versuche = 0 → ValueError", lambda: wirft(ValueError, geburtstags_wahrscheinlichkeit, 23, 0, random.Random(1))),
''',
    r'''
def geburtstags_wahrscheinlichkeit(personen, versuche, rng):  # REF
    if versuche <= 0:
        raise ValueError("versuche muss > 0 sein")
    treffer = 0
    for _ in range(versuche):
        tage = [rng.randrange(365) for _ in range(personen)]
        if len(set(tage)) < len(tage):
            treffer += 1
    return treffer / versuche
''',
    [
        "Wie erkennst du an einer Liste von Zahlen, ob ein Wert doppelt vorkommt, ohne zwei verschachtelte Schleifen?",
        "Monte-Carlo heißt: das Zufallsexperiment oft wiederholen und die **relative Häufigkeit** zählen. Eine Menge (`set`) entfernt Duplikate. Vergleiche ihre Größe mit der Ausgangsliste.",
        "Äußere Schleife über die Versuche. Darin eine Gruppe zufälliger Tage (0–364) erzeugen und auf Duplikate prüfen. Treffer zählen und zum Schluss durch die Anzahl der Versuche teilen.",
    ],
))
