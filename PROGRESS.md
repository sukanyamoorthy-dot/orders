# Goal
Migrate orders/ to Decimal-based money with no behavior change beyond rounding to cents.
# Steps
- [x] 1. Characterization tests for pricing (current rounded outputs)
- [x] 2. Introduce orders/money.py with helper to_decimal()/quantize()
- [x] 3. Convert pricing.py to Decimal
- [x] 4. Convert report.py and main.py; update tests
# Done
- Step 1 (f2ae09d): tests/test_pricing_characterization.py, 16 tests pinning apply_discount, line_total and order_total outputs to cents. Compared via round(float(x), 2) so they pass for float or Decimal results. Suite: 25 passed.
- Step 2 (dc97a58): orders/money.py with to_decimal() (floats via str(), rejects bool/None) and quantize() to cents with ROUND_HALF_UP. tests/test_money.py, 10 tests. Suite: 35 passed.
- Step 3 (25d5412): pricing.py on Decimal. TAX = Decimal("0.0825"); inputs go through to_decimal(); apply_discount/line_total return unrounded Decimal; only order_total quantizes (ROUND_HALF_UP). test_pricing.py now asserts exact Decimals (9.74, 97.43); half-cent characterization test tightened to 10.83; added an isinstance-Decimal check. Suite: 36 passed. `py -m orders.main` still prints revenue=19.47.
- Step 4 (uncommitted): report.summary sums from Decimal(0) via to_decimal() (still accepts float/int totals) and formats with quantize() instead of %.2f -- only visible change: half-cent averages now round up (0.015 -> 0.02; float gave 0.01). main.place drops the redundant round(). Tests: 3 new in test_report.py, new tests/test_main.py (isolates STOCK and _store). Suite: 40 passed. `py -m orders.main` still prints revenue=19.47 avg=19.47. MIGRATION COMPLETE.
# Gotchas
- Half-cent results differ by rounding mode: 10.825 rounds to 10.82 with float round() but 10.83 with Decimal ROUND_HALF_UP. The characterization test accepts either; DECIDED in step 2: ROUND_HALF_UP (money.ROUNDING). Test tightened to 10.83 in step 3.
- Existing tests/test_pricing.py::test_per_item_discount_is_applied expects 97.425 (also a half cent) with assertAlmostEqual(places=2). With ROUND_HALF_UP the Decimal result will be 97.43, and assertAlmostEqual(97.43, 97.425, places=2) FAILS (round(0.005, 2) == 0.01, verified). Fixed in step 3 (expects Decimal("97.43")).
- Run tests from sample-app/ (parent of orders/) using `py`; `python` is a Windows Store stub here.
