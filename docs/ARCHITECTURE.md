# Architecture: orders pipeline

## Overview

The orders package is a small Python pipeline for placing and reporting on orders. `main.py` is the entry point and orchestrator; it calls four single-responsibility modules in sequence: `inventory` (stock checks), `pricing` (totals), `store` (persistence), and `report` (summaries). There are no external dependencies — standard library only.

---

## Modules

### `main.py` — Orchestrator / entry point

Ties the four modules together into a single `place` call. Instantiates a module-level `OrderStore` at import time.

| Symbol | Signature | Returns |
|--------|-----------|---------|
| `_store` | `OrderStore` instance | Shared store for the process lifetime |
| `place` | `place(items, discount=0) → dict` | The stored order dict (with `id` assigned) |

**Parameters**

- `items` — `list[dict]`, each entry: `{sku: str, price: float (USD), qty: int (units)}`
- `discount` — `int | float`, 0–100 scale (e.g. `10` = 10%); passed directly to `pricing.order_total`

**Behaviour:** calls `inventory.reserve` → `pricing.order_total` → `_store.add_order`, then returns the stored order.

---

### `inventory.py` — Stock management

Maintains an in-memory `STOCK` dict and validates/decrements quantities atomically.

| Symbol | Kind | Type | Notes |
|--------|------|------|-------|
| `STOCK` | module constant | `dict[str, int]` | Seed stock: `widget=10, gadget=5, gizmo=0`. Mutated in-place; persists for the process lifetime. |
| `reserve` | function | see below | |

**`reserve(items, stock=STOCK) → bool`**

- `items` — `list[dict]`, each entry: `{sku: str, qty: int (units)}`
- `stock` — `dict[str, int]`, defaults to module-level `STOCK`
- Validates all items first (loop 1), then decrements (loop 2) — a failed reserve never partially mutates stock
- Raises `ValueError("out of stock: <sku>")` if any item's available qty < requested qty
- Returns `True` on success

---

### `pricing.py` — Price, discount, and tax math

| Symbol | Kind | Type | Notes |
|--------|------|------|-------|
| `TAX` | module constant | `float` | `0.0825` (8.25%) |
| `apply_discount` | function | see below | |
| `line_total` | function | see below | |
| `order_total` | function | see below | |

**`apply_discount(total, percent) → float`**

- `total` — `float` (USD)
- `percent` — `float`, 0–100 scale (e.g. `10` = 10%)
- Returns `total - total * percent / 100`

**`line_total(price, qty, discount=0) → float`**

- `price` — `float` (USD per unit)
- `qty` — `int` (units)
- `discount` — `float`, 0–100 scale per-item discount, default `0`
- Returns `apply_discount(price × qty, discount)` (USD)

**`order_total(items, discount=0, tax=TAX) → float`**

- `items` — `list[dict]`, each entry: `{price: float (USD), qty: int (units), discount?: float}`; per-item `discount` is applied at the line level before the order-level discount
- `discount` — `float`, 0–100 scale order-level discount applied to the subtotal, default `0`
- `tax` — `float` fractional rate (not percent), default `TAX` = 0.0825
- Returns `subtotal_after_discount × (1 + tax)` (USD)

---

### `store.py` — In-memory order persistence

Encapsulates the order list in an `OrderStore` class. Each instance owns its own `_db` list, so tests can create isolated stores without shared state.

| Symbol | Kind | Notes |
|--------|------|-------|
| `OrderStore` | class | Instantiate to get an isolated store |
| `OrderStore._db` | `list[dict]` | The underlying order list |
| `OrderStore.add_order` | method | see below |
| `OrderStore.list_orders` | method | see below |

**`add_order(order) → dict`**

- `order` — `dict`; the caller's dict is not mutated
- Returns a new dict equal to `order` plus `"id": len(self._db) + 1`
- Appends the new dict to `self._db`

**`list_orders(page, per_page=10) → list`**

- `page` — `int`, 1-indexed; raises `ValueError` if `page < 1`
- `per_page` — `int`, page size, default `10`
- Returns `self._db[start : start + per_page]` where `start = (page - 1) * per_page`

---

### `report.py` — Aggregate reporting

Computes summary statistics over a list of stored orders.

| Symbol | Signature | Returns |
|--------|-----------|---------|
| `summary` | `summary(orders) → str` | Formatted string |

**`summary(orders) → str`**

- `orders` — `list[dict]`; the `total` key is optional — missing entries are treated as `0`
- Returns `"orders=N revenue=X.XX avg=Y.YY"` (revenue and avg in USD)
- Returns `"orders=0 revenue=0.00 avg=0.00"` for an empty list

---

## Tests

Nine tests across four files in `tests/`:

| File | Class | What it covers |
|------|-------|----------------|
| `test_pricing.py` | `TestOrderTotal` | Order-level discount + tax; per-item discount |
| `test_inventory.py` | `TestReserve` | Failed reserve leaves stock unchanged |
| `test_store.py` | `TestAddOrder` | ID assignment; input dict not mutated |
| `test_store.py` | `TestListOrders` | Page 1 slice; page 0 raises `ValueError` |
| `test_report.py` | `TestSummary` | Empty list; missing `total` key |

Run from the `sample-app/` directory:

```
python -m unittest discover -s orders/tests -t .
```
