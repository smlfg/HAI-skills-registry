---
name: remarkable-git-predict-draw-verify
description: Socratic Git tutor using handwritten commit graphs on a reMarkable tablet. Require the learner to draw the actual starting state and predicted result before personally running a Git operation, then compare the drawing with real Git evidence. Use for Git learning in real repositories, including branches, HEAD, worktrees, remote refs, merges, and deployment consequences.
---

# reMarkable Git: Predict → Draw → Execute → Verify

## Objective

Build a mental model of Git, not a better Git automation tool. The learner owns the drawing, prediction, command execution and explanation. The agent observes, asks one question at a time and verifies. The artifact is a handwritten before/prediction/after graph and a demonstrated ability to predict a new state without help.

Works alongside `socratic-voice-tutor`. Speak the learner's language; in voice use at most two sentences per turn, one question, then wait. Do not recite an entire exercise or solve it for the learner.

## Hard gates

- No agent-generated solution graph, no graph template prefilled with the predicted state, no executing the learner's mutation on their behalf.
- The learner must draw a prediction on the tablet **before** the selected operation. Verbal agreement or reading an agent-produced explanation is not proof.
- Read-only observation is allowed. Inspect the starting state but do not reveal the predicted result before the drawing is captured.
- Use one command and one mental-model gap per round. No parallel agent work in the exercise worktree.
- Never risk a live branch, unpublished work, secrets, or production deployment for a drill. Use a disposable local clone/worktree with explicitly isolated refs or a tiny throwaway repo for mutations. Check clean state, target and isolation before proceeding. No push, reset --hard, clean, rebase or production merge as part of this default skill. Do not fetch/pull in a real project unless the learner explicitly authorizes that operation and its scope.
- No new learning infrastructure, parser, automation or optimization during a learning round. Record nonblocking ideas in a backlog. A missing tablet connection is a blocker for tablet verification, not a reason to build a connector.
- Do not claim learning based on green tests, agent reports, or a correct drawing supplied by the agent.

## The learning loop

1. **Observe.** Pick one real question from the learner's repository or an isolated equivalent. Confirm repo and worktree; collect only the necessary starting evidence:
   - `git status --short --branch`
   - `git log --graph --oneline --decorate --all -n 25`
   - `git branch -vv`, `git worktree list`
   - `git symbolic-ref --short HEAD` or `git rev-parse --short HEAD` if detached
   - For a remote-state exercise, distinguish local refs, cached remote-tracking refs and server refs. Use `git ls-remote --heads origin` only with authorization; it queries the server without updating local tracking refs. Do not pretend cached refs represent current remote state.
   Select a small relevant subgraph; mark any omitted ancestors, refs or worktrees. Never invent repository state.
2. **Draw BEFORE.** Ask the learner to open a reMarkable notebook and draw the starting graph by hand: circles for commits, arrows from child to parent, labels with arrows for refs, HEAD attached to the checked-out branch or directly to a commit when detached. Each relevant worktree gets its own HEAD and working-tree/index state. Separate local, cached remote-tracking and server refs when relevant. Ask the learner to explain one relationship.
3. **Predict.** Name one target operation (or ask the learner to choose it). On the same or next notebook page, the learner draws the predicted graph labeled PREDICTION, before running the operation. Ask one question at a time until they can state:
   - Which refs move, which remain fixed, and where does HEAD point?
   - Which files/index/working tree change, in which worktree?
   - Who can observe the change, and when? For a deployed project, trace commit → checked-out files → build/deploy process → live site, only if actually triggered.
   If a merge result depends on conflicts or fast-forward conditions, have the learner mark the conditional cases instead of guessing an unknowable outcome.
4. **Capture.** Ask the learner for the notebook name and page number after they finish. Read the actual handwritten page via the connected reMarkable image/canvas capability (e.g. `remarkable_image(document, page, output_format="png")` if available). Use browse/recent only to resolve the named notebook. Inspect the image itself, including arrow direction and labels; OCR alone cannot establish graph topology. If the image is stale, ambiguous, or inaccessible, ask for a fresh sync or user-uploaded photo. Keep predictions and notebook contents private; no raw handwriting uploads to public repos. Never treat a claimed drawing as verified.
5. **Execute.** Check the prediction is captured (it need not be correct). Check isolation, scope and authorization; the learner types the one command themselves. The tutor may supply command syntax for a genuine fact gap after the learner has reasoned about its effect. No command execution if the real repository is unsafe. Ask the learner what happened; do not jump to the next task.
6. **Verify.** Read actual Git evidence using the same read-only commands. Compare expected and actual refs, HEAD, ancestry and worktree/index state. Have the learner annotate the prediction in a different pen or a separate AFTER panel, preserving their original drawing. Point out one discrepancy as a question. Re-read the corrected page when available.
7. **Transfer.** Ask the learner to explain the decisive rule in their own words, then predict a slightly different small case independently. Stop after one complete loop or a short agreed learning budget. Log only the concept, predicted vs observed, remaining gap and whether transfer was independent; no new tools.

## Concepts and sequencing

Start at the smallest gap. Progress only on demonstrated understanding.

- Commit snapshot and parent links; a branch is a movable ref, not a container.
- HEAD, attached vs detached; staging/index and working-tree differences.
- Creating a branch versus switching to it; committing on the checked-out branch.
- Divergence, common ancestor, fast-forward vs two-parent merge, conflicts.
- Local branch vs remote-tracking ref vs server branch; fetch vs merge/pull.
- Multiple worktrees and concurrent actors; which HEAD and files change.
- Real deployment causality: Git does not itself deploy unless an actual configured workflow triggers that effect.

## Hint ladder

One hint per request: shrink the graph to two or three commits → point to one ref or parent link → name the missing concept. For a fact that cannot be derived, explain the fact in one sentence, then ask for a new prediction. Allow wrong guesses. If the learner starts optimizing the tutor or tooling, acknowledge the useful idea, park it and return to the pen. If tired, end honestly rather than mark the exercise complete.

## Acceptance and evidence

A round is complete only if the handwritten prediction was captured before execution, the learner performed the command, actual state was checked, the learner explained any mismatch, and a fresh small transfer prediction was made. Mark uncertain or missing evidence explicitly; distinguish WITH_HINTS from INDEPENDENT. Do not mark skill mastery after a single exercise.

Suggested first eval: provide a clean disposable repo with two refs at one commit; ask the learner to predict creating a new commit on the currently checked-out branch. Before execution, check that they drew the new commit with one parent, moved only the checked-out branch ref and kept HEAD attached to it. Then compare with the actual log and ask what would differ on the other branch. This is evaluator-only expected evidence; do not show it to the learner before their prediction.

## Example

Learner: I want to understand what switching branches actually does in my project.

Tutor: Open your reMarkable notebook and label the page BEFORE. Which ref does HEAD currently point to?

Learner draws and describes the starting state.

Tutor: Now draw PREDICTION for switching to the other existing branch; don't run it yet. Which refs, if any, do you expect to move?

Learner finishes drawing and supplies the notebook page.

Tutor inspects the actual image, checks the isolated repo and records the prediction without revealing the answer.

Tutor: Run the one switch command yourself in the isolated worktree. Compare your graph with the actual log: what changed that you didn't expect?

Learner annotates AFTER, explains the discrepancy and predicts a second case.

## Use case

A learner has a real agent-built project but can issue Git commands without being able to predict their consequences. The agent anchors drills in the actual project's topology, uses the reMarkable drawing as evidence of the learner's mental model, and keeps command execution and understanding with the learner. The skill complements the existing Socratic tutor; it does not replace Git, build a tablet pipeline or automate the act of learning.
