"""kurs.py – Kursrahmen für exam-notebook (Beispiel: AKIB2 Test 3, HHN WS 2026/27).

Pflicht: THEMEN_NAMEN, INTRO, SCHLUSS. Optional: MOCK_INTRO, IMPORTS, EXTRA.
"""

# Kürzel → Anzeigename. Die Kürzel müssen zu Aufgabe.thema in den ex_*.py passen.
THEMEN_NAMEN = {
    "T1": "Standardbibliotheken (os, datetime, time, random)",
    "T2": "NumPy",
    "T3": "Pandas",
    "T4": "Visualisierung (Matplotlib)",
}

# Pflicht-Imports der Setup-Zelle. Der except-Zweig fängt den falschen Kernel ab.
IMPORTS = r'''
try:
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
except ImportError:
    import sys
    print("❗ Falscher Kernel: pandas/NumPy/Matplotlib fehlen in", sys.executable)
    print("   Wähle als Kernel ~/venvs/global/bin/python (siehe README) und starte neu.")
    raise

try:
    import seaborn as sns
except ImportError:
    sns = None
    print("Hinweis: seaborn ist nicht installiert – für die Aufgaben nicht nötig (siehe README).")
'''

# Zusätzlicher Setup-Code: Datenfabriken, die mehrere Aufgaben teilen (jeder Aufruf = frische Kopie).
EXTRA = r'''
def beispiel_noten():
    """Frische Beispieldaten für die Themen 3 und 4."""
    return pd.DataFrame({
        "name": ["Anna", "Ben", "Cem", "Dana", "Emil", "Fatma",
                 "Gus", "Hanna", "Ida", "Jon", "Kai", "Lea"],
        "studiengang": ["AKI", "AKI", "WIN", "WIN", "AKI", "AKI",
                        "WIN", "WIN", "SEB", "SEB", "SEB", "AKI"],
        "modul": ["Mathe", "Mathe", "Mathe", "Mathe", "Prog", "Prog",
                  "Prog", "Prog", "Mathe", "Prog", "Mathe", "Mathe"],
        "semester": [1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2],
        "note": [1.3, 2.7, 5.0, 2.0, 1.0, 3.3, 4.0, 1.7, 2.3, 3.7, 1.7, 2.0],
    })
'''

INTRO = r'''
# Test 3 – Prüfungsvorbereitung: Libraries, Data Handling & Visualization

**AKIB2 Grundlagen KI-Programmierung (174041) · Test am Mo 07.12.2026, 09:45, A406**

Dieses Notebook ist ein **Trainingsplatz, keine Lösungssammlung**. Programmieren musst du selbst. Umfang und Quellen stehen in `EXAM_SCOPE.md`.

| Thema | Inhalt | Status im Kursplan |
|---|---|---|
| 1 | Standardbibliotheken: `os`, `datetime`, `time`, `random` | bestätigt |
| 2 | NumPy | erschlossen (Sitzung 8, nicht im Testtitel) |
| 3 | Pandas | bestätigt |
| 4 | Visualisierung mit Matplotlib | bestätigt |
| – | Probeklausur (gemischt, ohne Hinweise) | – |

### So arbeitest du

1. **Setup-Zelle ausführen** (einmal pro Sitzung).
2. Aufgabe lesen → **Verhalten vorhersagen** (auf Papier oder als Kommentar) → in der Lösungszelle programmieren.
3. **Prüfzelle** ausführen: ✅ alles bestanden · ❌ Tests rot (mit Meldung) · ⏳ noch offen.
4. Hinweise erst öffnen, wenn du **10 Minuten** festhängst, und dann nur einen nach dem anderen.
5. `Run All` ist jederzeit erlaubt. Offene Aufgaben brechen nichts ab.
6. **Lies die Prüfzelle erst nach deiner Vorhersage.** Sie berechnet das echte Verhalten. Wer vorher hineinschaut, übt nur Abschreiben.
7. Jede Aufgabe braucht nur die Setup-Zelle. Du kannst also überall einsteigen.

### Schwierigkeitsstufen (pro Thema 10 Aufgaben)

| Aufgabe | Stufe |
|---|---|
| 1–2 | Grundverständnis |
| 3–4 | Selbstständige Anwendung |
| 5–6 | Konzept & Randfälle |
| 7–8 | Debugging & Kombination |
| 9 | Prüfungsniveau |
| 10 | Transfer in einen unbekannten Kontext |

> **Der Test ist Multiple Choice auf Papier.** Viele Aufgaben verlangen deshalb eine `vorhersage_… = …`. Trag sie ein, **bevor** du Code ausführst. Eine falsche Vorhersage ist wertvoller als eine geratene richtige.
'''

MOCK_INTRO = r'''
---
## Probeklausur – gemischte Themen, ohne Hinweise

Fünf neue Aufgaben über alle Themen. **Regeln wie im Test:** keine Hinweise, kein Nachschlagen im Notebook oben, Zeitlimit **45 Minuten**. Stell dir einen Timer und arbeite die Aufgaben der Reihe nach durch.
'''

SCHLUSS = r'''
---
## Gesamtfortschritt und Teach-Back

Grüne Tests beweisen, dass dein Code funktioniert, **nicht**, dass du das Verhalten auf Papier vorhersagen kannst. Beantworte deshalb jede Frage laut oder schriftlich, **ohne Rechner**:

1. Was ist der Unterschied zwischen `df.loc[2:4]` und `df.iloc[2:4]`, wenn der Index `0, 1, 2, …` ist?
2. Welche Form hat `np.ones((3, 4)).mean(axis=0)`, und warum?
3. Warum ändert `df[df["note"] > 4]["note"] = 5.0` in pandas 3 nichts?
4. Was gibt `random.shuffle(liste)` zurück, und wo steht danach das Ergebnis?
5. Was ist der Unterschied zwischen `Figure` und `Axes`, und welches Objekt liefert `plt.subplots(2, 2)`?
6. Was ergibt `date(2026, 12, 7) - date(2026, 12, 4)`, und welchen Typ hat das Ergebnis?

Kannst du eine Frage nicht sicher beantworten, wiederhole die passende Aufgabe ohne Hinweise.
'''
