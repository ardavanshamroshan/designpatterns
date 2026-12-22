# Five SOLID principles in Python

Run one lesson per principle and explore the source folders below. For the wider context, read the [design patterns guide](https://ardavanshamroshan.github.io/system-design/design/design-patterns).

## Requirements

- Python **≥ 3.14**
- [uv](https://docs.astral.sh/uv/)

```bash
uv sync
uv run srp
uv run ocp
uv run lsp
uv run isp
uv run dip
```

## SOLID

| Principle | Folder | Status | Run |
|-----------|--------|--------|-----|
| **S** — Single Responsibility | [`solid/single_responsibility/`](solid/single_responsibility/) | Ready | `uv run srp` |
| **O** — Open/Closed | [`solid/open_closed/`](solid/open_closed/) | Ready | `uv run ocp` |
| **L** — Liskov Substitution | [`solid/liskov/`](solid/liskov/) | Ready | `uv run lsp` |
| **I** — Interface Segregation | [`solid/interface_segregation/`](solid/interface_segregation/) | Ready | `uv run isp` |
| **D** — Dependency Inversion | [`solid/dependency_inversion/`](solid/dependency_inversion/) | Ready | `uv run dip` |
