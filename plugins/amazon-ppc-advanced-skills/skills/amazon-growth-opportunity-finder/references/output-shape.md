# Output Shape

Shared answer shape for every skill in this repository. The canonical copy is `shared/output-shape.md`; each skill carries a copy at `references/output-shape.md`. Edit the canonical copy, then run `make sync-shared`.

The reader is a seller or PPC manager who wants to know what to do. Put that first, keep the rest short, and put the full machine-readable rows last.

## Order

1. **Result.** At most 5 short lines, before anything else: what to change, the money involved, how many rows need approval, and the one caveat that matters most. No headings or tables inside it. It replaces any executive summary or executive verdict section the skill lists.
2. **Changes to approve.** One table with only the rows that propose a change: `Row | Entity | Change (current > proposed) | Why | Status`. Write "No changes proposed" when there are none. A skill that does not propose account changes (for example the report migration check) uses this table for its to-do list: `Row | Task | Due | Why`.
3. **The skill's own sections**, in the order its Output Format lists them, written short (rules below).
4. **Action rows (CSV).** The full action rows from the skill's schema, in one fenced `csv` block at the end. This is the only place every field appears.

## Rules

- Data coverage and thresholds: at most 5 lines. Name what is missing and what it does to confidence; do not restate the rules.
- Tables: at most 15 rows each. Summarize the rest as counts (for example "31 more terms below the sample threshold"). Never drop a row that proposes a change.
- Do not repeat a number or a reason in more than one section. Refer to the row ID instead.
- Skip a section that would be empty, or write "None" in one line.
- Monitoring: one line per checkpoint (3, 7, 14 days) for the whole plan, plus row-specific rollback rules only where they differ.
- Plain words. Explain a status or label the first time it appears, in a few words.
- Aim for a few hundred words of text plus tables for one account and one window. The user can ask for full detail; then expand the sections, not the Result.
