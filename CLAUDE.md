# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Run everything from `sample-app/` (the parent of `orders/`), because modules import via the `orders` package (`from orders import ...`). On this machine use `py`; `python` is a Windows Store stub.

Run the app:
```
py -m orders.main
```

Run tests:
```
py -m pytest orders/tests
```

Run a single test file:
```
py -m pytest orders/tests/test_pricing.py
```

No external dependencies — standard library only.

## Architecture

This is a small Python orders pipeline. The entry point is `main.py`, whose `place(items, discount)` reserves stock, prices the order and stores it.

- **`money.py`** — Decimal money helpers. `to_decimal()` converts int/float/str/Decimal (floats go through `str()` to avoid binary noise; bool/None raise `TypeError`). `quantize()` rounds to cents with `ROUND_HALF_UP` (10.825 -> 10.83).
- **`inventory.py`** — Checks and decrements in-memory stock (`STOCK` dict). Raises `ValueError` on insufficient quantity. The `stock` parameter defaults to the module-level `STOCK` dict, so mutations persist across calls within a process.
- **`pricing.py`** — Price, discount and tax math (the only real logic). `order_total(items, discount, tax)` applies per-item discounts, sums, applies the order discount, then tax. All math is Decimal; `apply_discount` and `line_total` return unrounded Decimals, and only `order_total` rounds to cents.
- **`store.py`** — `OrderStore` class holding orders in an in-memory list (`_db`); resets on restart. `add_order` assigns sequential ids; `list_orders(page, per_page)` is 1-based and raises `ValueError` for page < 1.
- **`report.py`** — `summary(orders)` returns `"orders=N revenue=R avg=A"`, amounts as Decimal cents. Handles an empty list and orders missing `"total"`.

`main.py` keeps a module-level `_store`; tests that call `place()` patch `inventory.STOCK` and `main._store` (see `tests/test_main.py`).

Tests live in `tests/` (unittest style, run with pytest). `test_pricing_characterization.py` pins pricing outputs from before the Decimal migration.

`legacy_copy_*.py` are filler — ignore them.

## Gotchas

- `apply_discount` takes percent on a 0-100 scale (10 = 10% off); `tax` is a fraction (0.0825 = 8.25%).
- Money amounts are `Decimal`. Compare against `Decimal("...")` in tests, not floats: `assertAlmostEqual(Decimal, float)` raises `TypeError`.
- Rounding is `ROUND_HALF_UP` (`money.ROUNDING`), so half cents round up, unlike float `round()` / `"%.2f"`.

The Decimal money migration is complete; its history and decisions are in `PROGRESS.md`.
