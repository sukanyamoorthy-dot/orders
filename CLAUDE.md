# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Run the app:
```
python main.py
```

Run tests (from the repo root or `orders/` directory):
```
python -m pytest tests/
```

Run a single test file:
```
python -m pytest tests/test_pricing.py
```

No external dependencies — standard library only.

## Architecture

This is a small Python orders pipeline. The top-level entry point is `main.py`, which orchestrates the four modules:

1. **`inventory.py`** — Checks and decrements in-memory stock (`STOCK` dict). Raises `ValueError` on insufficient quantity. The `stock` parameter defaults to the module-level `STOCK` dict, so mutations persist across calls within a process.

2. **`pricing.py`** — Computes `order_total(items, discount, tax)`. **Known bug:** `apply_discount` treats `percent` as a raw multiplier (e.g., `discount=10` subtracts 10× the total, not 10%). Marked as a legacy module with no tests.

3. **`store.py`** — Persists orders using a mutable default argument (`db=[]`) as an in-memory list. This means the store accumulates across all calls in a process lifetime and resets on restart. `list_orders` pagination has an off-by-one: `start = page * per_page - 1` makes page 1 start at index 0 but page 0 start at index -1.

4. **`report.py`** — Computes count/revenue/average from a list of order dicts. Crashes with `ZeroDivisionError` on an empty list.

The `tests/` directory exists but contains only `__init__.py` — no tests are written yet.

## Gotchas

pricing.apply_discount takes percent as 0-100
