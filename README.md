<div align="center">
  <img src=".github/readme/banner.png" alt="SOLID in Python" width="100%">
</div>

# Five SOLID principles in Python

I wrote these five runnable Python examples to show which assumptions a design makes about its callers. Try changing a rectangle’s height, then repeat the operation with a square. The difference in area makes the substitution problem visible. For the wider context, read the [design patterns guide](https://ardavanshamroshan.github.io/system-design/design/design-patterns).

[معرفی فارسی](README.fa.md) · [Design Patterns](https://ardavanshamroshan.github.io/designpatterns/)

## Requirements

- Python **≥ 3.14**
- [uv](https://docs.astral.sh/uv/)

```bash
uv sync
uv run lsp
```

## Check all five examples

From the repository root, run `python3.14 -m unittest discover -s tests -v`. The [five tests](tests/test_solid.py) show what each caller can rely on, including the deliberate mismatch in the square example. The suite needs only the Python standard library.

## Why does the square fail?

The [Liskov example](solid/liskov/main.py) sets a rectangle’s height to 10 and expects the width to stay fixed. Read the two output lines from `uv run lsp`.

```text
Expected: 20, Actual: 20
Expected: 50, Actual: 100
```

The rectangle starts at width 2. The square starts at width 5, but setting its height also changes its width. The caller depends on a promise that the square cannot keep. Try expressing the calculation in terms of area alone. Would the caller still need to change either dimension?

## SOLID

| Principle | Folder | Example | Run |
|-----------|--------|--------|-----|
| **S** — Single Responsibility | [`solid/single_responsibility/`](solid/single_responsibility/) | Journal entries and file storage | `uv run srp` |
| **O** — Open/Closed | [`solid/open_closed/`](solid/open_closed/) | Composable product filters | `uv run ocp` |
| **L** — Liskov Substitution | [`solid/liskov/`](solid/liskov/) | Rectangle and square setters | `uv run lsp` |
| **I** — Interface Segregation | [`solid/interface_segregation/`](solid/interface_segregation/) | Printer, scanner and fax interfaces | `uv run isp` |
| **D** — Dependency Inversion | [`solid/dependency_inversion/`](solid/dependency_inversion/) | Family relationship queries | `uv run dip` |

The journal example writes `journal.txt` beside its script. Run it in a working copy where that file can be replaced.
