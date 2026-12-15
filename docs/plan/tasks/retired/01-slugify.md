# 01 — Add textkit.slug.slugify

**Repo:** .
**Depends on:** none
**Owns:**
- textkit/slug.py
- tests/test_slug.py

## Goal
Add a `slugify(text)` helper in a new `textkit.slug` module that turns arbitrary
text into a URL-safe slug, with pytest tests covering it. Callers need a
predictable, lossless-enough transform for building paths and anchors from
titles, with defined behaviour at the edges (empty input, punctuation-only
input, wrong type) rather than whatever `str` methods happen to do.

## Context
- textkit/__init__.py:1 — the package is a docstring only; there are no
  re-exports, so `textkit.slug` is reached by importing the submodule and this
  task does not touch `__init__.py`.
- tests/test_placeholder.py:1-5 — the existing test shape to follow: plain
  module-level `test_*` functions, bare `assert`, no fixtures, no classes.
- pyproject.toml:14-16 — `testpaths = ["tests"]` and `pythonpath = ["."]`, so a
  new file under `tests/` is collected with no config change.
- CLAUDE.md — the test command and report glob the Checks below use.
- Baseline measured on commit 591463b: the suite is 1 passing test, 0 skipped.

## Acceptance
- [ ] AC1 `slugify("Hello, World!")` returns `"hello-world"`: the result is
      lowercase and contains only ASCII letters, digits and `-`.
- [ ] AC2 Runs of non-alphanumeric characters collapse to one `-`, and the
      result has no leading or trailing `-`. `slugify("  Hello --  Wide   World!  ")`
      returns `"hello-wide-world"`.
- [ ] AC3 `slugify("")` returns `""` and `slugify("!!!")` returns `""` — an
      input with no alphanumeric characters yields the empty string, not `"-"`
      and not an exception.
- [ ] AC4 `slugify(None)` raises `TypeError`. A non-`str` argument raises
      `TypeError` rather than returning a value or raising `AttributeError`.
- [ ] AC5 `pyproject.toml`, `textkit/__init__.py` and `tests/test_placeholder.py`
      are unchanged: the helper needs no new dependency, no packaging change and
      no re-export.

## Checks
- `slug-unit` test — AC1, AC2, AC3, AC4
  run: `pytest --junitxml=reports/TEST-pytest.xml`
  report: `reports/TEST-*.xml`
  min-passing: 5  max-skipped: 0
- `no-shared-file-edits` command — AC5
  run: `git diff --exit-code main...HEAD -- pyproject.toml textkit/__init__.py tests/test_placeholder.py`
- `slug-api-shape` read — AC1, AC4
  how: the diff defines exactly one public name, `slugify`, taking a single
  positional parameter; the module imports only from the standard library; the
  `TypeError` is raised explicitly rather than leaking from a `str` method.

## Out of scope
- Any change to `textkit/__init__.py`, including re-exporting `slugify` at
  package level. Task 02 must not touch it either, and neither owns it.
- Unicode transliteration (mapping accented letters onto their ASCII bases).
  Non-ASCII
  characters are non-alphanumeric for AC2's purposes and collapse to `-`.
- `textkit/count.py` and `tests/test_count.py`, which belong to task 02.
- A maximum slug length, a custom separator, or any keyword options.

## Outcome
Merged 2026-12-14 at 37d3833650b442c3f4a24a10e6a27d84bf6676cb. `textkit/slug.py` adds `slugify(text)`, with tests in `tests/test_slug.py`. No shared file was edited.
