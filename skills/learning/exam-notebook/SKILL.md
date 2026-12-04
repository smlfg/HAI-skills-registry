---
name: exam-notebook
description: Exam-prep Jupyter notebook for a programming test, built from the course material. Per exam topic it has 10 coding exercises that get progressively harder, with hidden hints, prediction variables and a progress tracker, plus a mock exam. Every test is validated against reference solutions that never ship with the notebook. Use when the user wants a practice notebook or exam preparation for a coding test.
---

# Exam Notebook

The notebook is a **training ground**: the student does the cognitive work, and the notebook only measures it. You write the exercises and their **reference solutions** in a generator folder. `scripts/build.py` turns that folder into the notebook and proves every test against the references. The references stay in the generator folder and never ship.

The complete worked example is `examples/akib2-test3/` (4 topics × 10 exercises + 5 mock problems). **Copy its shape instead of inventing one.** How to write exercises and checks: [AUTHORING.md](AUTHORING.md).

## Steps

1. **Scope.** Read the course material yourself: course plan, slides, previous exercises, announcements. Write `EXAM_SCOPE.md` next to the notebook. List every topic as **confirmed** (test title or course plan) or **inferred**, each with its source. Also list what you excluded and why, plus the test format (paper MC? coding?).
   *Done when* every topic has a status and a source, and every open question (unread announcements, missing slides) is named.

2. **Environment.** Find an interpreter that has the libraries the topics need, plus `nbformat`. Course venvs often lack them. Install packages only after the user says yes.
   *Done when* `python3 -c "import nbformat, <libs>"` succeeds on the chosen interpreter.

3. **Generator folder.** Create it in the scratchpad: `kurs.py` + one `ex_<topic>.py` per topic + `ex_mock.py`, laid out like the example. Never put it next to the notebook.

4. **Write and gate one topic at a time.** Write the topic's 10 exercises along the ladder in AUTHORING.md. Then run:
   ```bash
   MPLBACKEND=Agg python3 -I -W ignore ~/.claude/skills/exam-notebook/scripts/build.py <gen> <scratch>/test.ipynb --teil
   ```
   *Done when* (a) shows no errors and nothing finished, and (b) shows every exercise finished. A red (b) means the test or the reference is wrong. Fix whichever one disagrees with the task text, never by loosening the task.

5. **Mock exam.** 5 mixed problems that combine topics, no hints, the same gate.

6. **Final build** into the target folder (without `--teil`).
   *Done when* the output ends with `ALLE PRÜFUNGEN GRÜN`, which requires structure, run (a) stubs, run (b) references and run (d) every exercise standalone to pass.

7. **Real kernel smoke test** on a copy: `jupyter nbconvert --to notebook --execute <copy>`. Zero error outputs. If nbconvert is missing, say so in the final message.

8. **README.md** next to the notebook: which kernel to pick (with the full interpreter path), the per-exercise flow, a day plan up to the test date, optional install lines for the user to run.

9. **Keep the generator.** Copy the green generator folder to `examples/<kurs>-<test>/` in this skill, so the references survive scratchpad cleanup and the notebook can be rebuilt.

## Final message

Name the three files, the kernel, and what is **not** verified: inferred topics, unread sources, missing libraries, and the real kernel if step 7 was skipped.

## Example

"Test 3 on Monday: Libraries, Data Handling & Visualization. Make me a practice notebook."

The run produces a scope file with three confirmed topics (stdlib, pandas, matplotlib) and one inferred topic (NumPy, taught before the test but not named in its title). The notebook has 40 exercises plus 5 mock problems, 247 checks in total. Stubs leave 0/45 finished, the references finish 45/45, and every exercise also runs standalone. Exercise 3.7 ships pandas chained-assignment code that silently does nothing under Copy-on-Write. The student predicts the outcome and then repairs it. Full generator: `examples/akib2-test3/`.

## Use case

A learner has a programming test in a few days and wants active practice instead of reading slides. The notebook turns each topic into graded work from basic to transfer level and shows honest progress. Because every test is proven against a reference that is not in the notebook, a red check means the student's code is wrong, not the exercise.
