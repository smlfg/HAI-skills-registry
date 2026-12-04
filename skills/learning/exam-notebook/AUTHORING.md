# Writing exercises for exam-notebook

Reference for step 4 of `SKILL.md`. Model file: `examples/akib2-test3/ex_t1.py`.

## The difficulty ladder (exactly 10 per topic)

| Nr | Level | Shape |
|---|---|---|
| 1–2 | Grundverständnis | one concept, one call |
| 3–4 | Anwendung | apply it unaided to a small task |
| 5–6 | Konzept & Randfälle | edge cases plus a **misconception** (in-place → `None`, view vs copy, inclusive vs exclusive) |
| 7–8 | Debugging & Kombination | 7: the stub **is the buggy code**, the student repairs it; 8: two concepts combined |
| 9 | Prüfungsniveau | what a strong exam task looks like |
| 10 | Transfer | an unfamiliar context (simulation, game, other domain) |

`build.py` enforces 10 per topic. The level comes from the number.

## `Aufgabe(...)` fields

`thema, nr, titel, lernziel, aufgabe, erwartet, stub, checks, ref, hinweise, vor`

- **aufgabe** states requirements, never the implementation. **erwartet** gives concrete input → output.
- **stub** is the signature + docstring + `# TODO` + `raise NotImplementedError`. Debug exercises ship the buggy code instead.
- **ref** is the full reference solution. It must contain the marker `# REF`. The build fails if the marker or a reference body shows up in the notebook.
- **hinweise** has exactly 3 entries: a conceptual question → a principle or mental model → a structural outline. No code that reveals the solution.
- **vor** holds helper code above the check call: data factories, tempdir setups, the "truth" for predictions.

## Checks

`checks` is a list of entries `("Was geprüft wird", lambda: <bool>)`. The count is fixed, so progress can show `x/y` tests. Helpers from the setup cell:

- `erwarte(ist, soll, text)` compares floats, NumPy and pandas tolerantly and raises a readable message.
- `wirft(FehlerTyp, f, *args)` checks that the call raises exactly this error.
- `vorhersage(var, wahr)` checks a **prediction variable**. `None` counts as "open".

`pruefe` catches every exception, so **Run All never breaks**. Stub `NotImplementedError` → ⏳, anything else → ❌ with its message.

## Prediction variables

For tests on paper (MC), most exercises from level 3 up get a `vorhersage_x = None  # TODO` in the stub. Compute the truth **by executing** the snippet inside `vor`, and keep the literal answer out of the notebook. `None` is the open marker, so a value that is itself `None` must be asked for as a type name string (`"NoneType"`).

## Independence and determinism

- Each check builds **fresh data** from a factory function. Shared factories go into `kurs.EXTRA`. Never mutate shared state.
- `random`: pass `random.Random(seed)` in and test properties or reproducibility. Don't hard-code drawn values.
- Dates: pass them as parameters, never `today()`. No wall-clock assertions beyond a lower bound.
- Files: only inside `tempfile.TemporaryDirectory()`.
- Plots: functions return `(fig, ax)` without `plt.show()`. Check `ax.lines`, `ax.patches`, `ax.collections`, `ax.images`, `ax.texts`, `get_title()`. For categorical tick labels, call `fig.canvas.draw()` first.
- Check every "original unchanged" requirement explicitly.

## Library gotchas (pandas 3 / NumPy 2 / Matplotlib 3.11)

- pandas 3: strings have dtype `str`, so don't assert dtype names. **Copy-on-Write** means chained assignment does nothing and only warns: good debug material. `isocalendar()` yields `UInt32`; `erwarte` tolerates differing index dtypes.
- NumPy: compare with `erwarte` (`allclose`), never via repr. `.5` rounding cases are binary traps, so pick test data that avoids them.
- Matplotlib: `plt.subplots()` returns a **tuple**; with several axes, `axes` is an ndarray.

## Gate failures

- **(a) finished without a solution:** the check is too weak (it passes on the stub). Add a check that only the real behaviour satisfies.
- **(b) red:** recompute the expected value by hand. If the task text is ambiguous, sharpen the task text.
- **(d) red:** the exercise depends on state from another cell. Move that state into `vor` or `kurs.EXTRA`.
