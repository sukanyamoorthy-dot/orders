# Goal
Migrate orders/ to Decimal-based money with no behavior change beyond rounding to cents.
# Steps
- [x] 1. Characterization tests for pricing (current rounded outputs)
- [x] 2. Introduce orders/money.py with helper to_decimal()/quantize()
- [ ] 3. Convert pricing.py to Decimal
- [ ] 4. Convert report.py and main.py; update tests
# Done
- Step 1 (f2ae09d): tests/test_pricing_characterization.py, 16 tests pinning apply_discount, line_total and order_total outputs to cents. Compared via round(float(x), 2) so they pass for float or Decimal results. Suite: 25 passed.
- Step 2 (uncommitted): orders/money.py with to_decimal() (floats via str(), rejects bool/None) and quantize() to cents with ROUND_HALF_UP. tests/test_money.py, 10 tests. Suite: 35 passed.
# Gotchas
- Half-cent results differ by rounding mode: 10.825 rounds to 10.82 with float round() but 10.83 with Decimal ROUND_HALF_UP. The characterization test accepts either; DECIDED in step 2: ROUND_HALF_UP (money.ROUNDING). Tighten that test to 10.83 in step 3, once pricing returns Decimal (it would fail against the float code now).
- Existing tests/test_pricing.py::test_per_item_discount_is_applied expects 97.425 (also a half cent) with assertAlmostEqual(places=2). With ROUND_HALF_UP the Decimal result will be 97.43, and assertAlmostEqual(97.43, 97.425, places=2) FAILS (round(0.005, 2) == 0.01, verified). Change the expected value to 97.43 in step 3.
- Run tests from sample-app/ (parent of orders/) using `py`; `python` is a Windows Store stub here.
