# 02 — Add textkit.count.wordcount

**Repo:** .
**Depends on:** none
**Owns:**
- textkit/count.py
- tests/test_count.py

## Goal
Add a `wordcount(text)` helper in a new `textkit.count` module that returns the
number of whitespace-separated words in a string, with pytest tests covering it.
Callers need one agreed answer for what a "word" is, and defined behaviour for
empty, whitespace-only and wrong-typed input rather than a per-call-site
`len(x.split())` that differs on the edges.

## Context
- textkit/__init__.py:1 — the package is a docstring only; there are no
  re-exports, so `textkit.count` is reached by importing the submodule and this
  task does not touch `__init__.py`.
- tests/test_placeholder.py:1-5 — the existing test shape to follow: plain
  module-level `test_*` functions, bare `assert`, no fixtures, no classes.
- pyproject.toml:14-16 — `testpaths = ["tests"]` and `pythonpath = ["."]`, so a
  new file under `tests/` is collected with no config change.
- CLAUDE.md — the test command and report glob the Checks below use.
- Baseline measured on commit 591463b: the suite is 1 passing test, 0 skipped.

## Acceptance
- [ ] AC1 `wordcount("one two three")` returns `3`. Words are the maximal runs
      of non-whitespace characters, so punctuation attached to a word does not
      split it: `wordcount("it's a dog-eared book")` returns `4`.
- [ ] AC2 Repeated, leading and trailing whitespace of any kind (spaces, tabs,
      newlines) does not add to the count: `wordcount("  a\tb\n\nc  ")` returns
      `3`.
- [ ] AC3 `wordcount("")` returns `0` and `wordcount("   \n ")` returns `0`.
- [ ] AC4 `wordcount(None)` raises `TypeError`. A non-`str` argument raises
      `TypeError` rather than returning a count — in particular a list of
      strings is not counted as its length.
- [ ] AC5 `pyproject.toml`, `textkit/__init__.py` and `tests/test_placeholder.py`
      are unchanged: the helper needs no new dependency, no packaging change and
      no re-export.

## Checks
- `count-unit` test — AC1, AC2, AC3, AC4
  run: `pytest --junitxml=reports/TEST-pytest.xml`
  report: `reports/TEST-*.xml`
  min-passing: 5  max-skipped: 0
- `no-shared-file-edits` command — AC5
  run: `git diff --exit-code main...HEAD -- pyproject.toml textkit/__init__.py tests/test_placeholder.py`
- `count-api-shape` read — AC1, AC4
  how: the diff defines exactly one public name, `wordcount`, taking a single
  positional parameter and returning an `int`; the module imports only from the
  standard library; the `TypeError` is raised explicitly rather than leaking
  from a `str` method.

## Out of scope
- Any change to `textkit/__init__.py`, including re-exporting `wordcount` at
  package level. Task 01 must not touch it either, and neither owns it.
- Counting characters, lines or sentences, and any locale- or language-aware
  tokenisation.
- `textkit/slug.py` and `tests/test_slug.py`, which belong to task 01.
- Keyword options such as a custom separator or a stop-word list.

## Outcome
Merged 2026-12-14 at 9fa81df19665b40c8d5db5f881725ddd076018e2. `textkit/count.py` adds `wordcount(text)`, with tests in `tests/test_count.py`. No shared file was edited.
