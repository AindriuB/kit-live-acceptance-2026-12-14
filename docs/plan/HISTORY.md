# History

What was built, newest first. Append-only. Only `scribe` edits this file.

**Read this before redesigning anything.** The `Cost` line on each entry is the
point of the file — it is where the sessions that already tried the obvious
approach tell you what happened.

Do not load this file to find out whether something exists. It grows without
bound. `HISTORY-INDEX.md` carries one row per entry; scan that, then grep this
file for the exact heading it names. Every entry added here gets its index row
in the same commit.

<!--
## YYYY-MM-DD — <what landed>
<Two or three sentences: what it does now that it did not before.>
**Cost:** <what was hard, what was tried and abandoned, what not to retry.>
-->

## 2026-12-14 — Added textkit.slug.slugify
`slugify(text)` in the new `textkit.slug` module turns text into a lowercase ASCII slug, with runs of other characters collapsed to one `-` and no leading or trailing `-`. Input with no alphanumerics gives `""`, and a non-`str` argument raises `TypeError`.
**Cost:** Nothing abandoned. Non-ASCII letters are not transliterated and collapse to `-`. The helper is not re-exported from `textkit/__init__.py`, so callers import the submodule.

## 2026-12-14 — Added textkit.count.wordcount
`wordcount(text)` in the new `textkit.count` module returns the number of whitespace-separated words in a string. Empty and whitespace-only input give 0, and a non-`str` argument raises `TypeError`.
**Cost:** Nothing abandoned. The helper is not re-exported from `textkit/__init__.py`, which neither this task nor task 01 owns, so callers import the submodule.
