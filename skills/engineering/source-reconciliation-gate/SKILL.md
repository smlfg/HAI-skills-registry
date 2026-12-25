---
name: source-reconciliation-gate
description: Count a data source against its original before building anything on it, so an incomplete index, export or cache cannot pass as the full dataset. Use when starting an analysis, dashboard, ETL, migration or ML feature set on data someone else prepared, when two sources seem to hold the same records, or when a metric looks implausible.
---

# Source Reconciliation Gate

The convenient source (a search index, an export, a cache, a summary table) is often a lossy copy. Charts built on it still render, tests still pass, and clusters can still be stable. None of that shows the data is complete. This gate compares the source with its original first and allows building second.

## Procedure

1. **List every representation of the data.** Original logs, rendered pages, database, index, export, backup. For each one, note who wrote it, when, and from what.
2. **Name the most original one you can reach.** Convenience is not authority. If the original is out of reach, say so and treat completeness as `UNKNOWN`.
3. **Write down what "same" means.** Pick the join key and the unit (record, message, event) before counting.
4. **Reconcile per entity and per group, not just in total.** For each entity, compare counts in both sources. Then break the result down by origin, type and period. Losses usually sit in a few groups, and a total hides them.
5. **List what exists in only one source.** Include record types the convenient source has no name for. An unknown type is a finding, not noise.
6. **Look for impossible groups.** Examples: conversations without a single reply, orders without items, a category that is always zero. Explain each one before going on.
7. **Separate zero from not recorded.** Decide per group whether a field was recorded at all. If it was not, store `NULL` and show the coverage.
8. **Check every "the data doesn't have this" claim against the schema.** Read the column list again. Such claims spread into docs, prompts and user interfaces and are rarely questioned later.
9. **Give a verdict and record it** with the counts and the query that produced them. Turn the key totals into an automated check, so a rebuild fails when they drift.

## Verdict

| Verdict | Condition | Next step |
|---|---|---|
| `build` | Counts match per group, or every difference is explained and harmless | Build, keep the check |
| `switch source` | The original is reachable and more complete | Rebuild from the original |
| `build with limits` | The original is unreachable or partly missing | Show coverage next to every number |
| `stop` | Differences are large and unexplained | Investigate, build nothing |

## If you find the problem late

1. Stop adding features.
2. List every number, chart and document that depends on the bad source, and mark them invalid.
3. Rebuild from the better source. Do not carry over old parameters or thresholds without testing them again.
4. Tell the owner plainly what was wrong, since when, and which results no longer hold.

## Pitfalls

- **Assuming two sources are "the same data in two formats".** That is a hypothesis. Count it.
- **Spot-checking the derived table against the source it came from.** This proves the copy is faithful, not that the source is complete.
- **Reading stability as validity.** A clustering can repeat almost perfectly on broken input.
- **Accepting a clean console, a rendered chart or a worker's "verified" as evidence** about the data.
- **Handing an unchecked data claim to subagents as a hard constraint.** They will build on it faithfully.
- **Exposing private content while checking.** Counts, keys, types and lengths are normally enough. Do not print records.

## Example

Numbers are illustrative.

> **User:** Build a dashboard of our support chats. There is a search database with all messages.
>
> **Agent:** Before building, I compared the search database with the archived chat pages.
>
> | Channel | Chats | Agent replies in database | Agent replies in archive |
> |---|---|---|---|
> | Web | 5,000 | 21,400 | 21,400 |
> | App | 3,000 | 0 | 12,900 |
>
> Verdict: `switch source`. The database has no agent replies for the app channel, so reply ratios and workload shares would be wrong. The archive also contains 8,000 system events the database does not have. I will build from the archive and make these totals a check in the import.

## Use case

You give an agent a large history of logs, chats or transactions and ask for insights. The agent finds a tidy database and wants to start charting. Run this skill first: a short comparison with the original decides whether the database can carry the analysis, which groups need a coverage note, and which questions the data cannot answer at all.
