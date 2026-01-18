AI Code Review Assignment (Python)
Candidate

Name: Meron Yeneneh

Approximate time spent: ~77 minutes

Task 1 — Average Order Value
1) Code Review Findings
Key issues

Incorrect denominator: The function sums only non-cancelled orders but divides by the total number of orders. This produces incorrect averages whenever cancelled orders are present.

Division by zero: An empty orders list results in a ZeroDivisionError.

Assumed data shape: The implementation assumes every order contains "status" and "amount", which can raise KeyError if the data is incomplete.

Edge cases

Empty input list

All orders cancelled (results in a misleading 0.0)

Missing keys or non-numeric amounts

Case sensitivity in "cancelled" status values

Overall, the function does not fail safely when given imperfect real-world data.

2) Fix Implemented

Track the count of valid (non-cancelled) orders separately from the total list length.

Prevent division by zero when no valid orders are present.

Access dictionary fields defensively to avoid runtime errors.

Keep the logic simple and focused on correctness rather than over-validation.

Corrected implementation is provided in correct_task1.py.

3) Explanation Review & Rewrite

Corrected Explanation

This function computes the average order value by summing the amounts of non-cancelled orders and dividing by the number of non-cancelled orders. Cancelled orders are excluded from both the total and the divisor. If no valid orders are present, the function handles the case explicitly instead of failing with a runtime error.

4) Final Judgment

Decision: Request Changes

Justification: The original implementation contains a logical error in how the average is calculated and does not safely handle common edge cases. The issues are fixable with small, targeted changes.

Confidence & unknowns: High confidence in the identified issues. The expected behavior when all orders are cancelled depends on business requirements, which are not specified.

Task 2 — Count Valid Emails
1) Code Review Findings
Key issues

Overly permissive validation: Checking only for the presence of "@" allows many invalid strings (e.g., "@", "a@", "@b") to be counted as valid.

Unsafe assumptions about input: The function assumes all elements are strings. None or other data types will cause runtime errors.

Mismatch with explanation: The explanation claims invalid entries are safely ignored, which is not true in practice.

2) Fix Implemented

Apply basic email validation: exactly one "@" with non-empty local and domain parts.

Skip non-string and None values instead of crashing.

Keep validation intentionally lightweight rather than attempting full RFC compliance.

Corrected implementation is provided in correct_task2.py.

3) Explanation Review & Rewrite

Corrected Explanation

This function counts email addresses that meet a minimal validity check: exactly one "@" character with non-empty text on both sides. Non-string and None values are skipped safely. The validation is intentionally simple and suitable for basic filtering, not strict email verification.

4) Final Judgment

Decision: Request Changes

Justification: The original function does not meaningfully validate emails and fails on common input edge cases. While the fix improves safety and correctness, more advanced validation may be required depending on usage.

Confidence & unknowns: High confidence in the identified issues. It is unclear whether stricter validation is required for the intended use case.

Task 3 — Aggregate Valid Measurements
1) Code Review Findings
Key issues

Incorrect averaging logic: The function sums only non-None values but divides by the total list length, producing incorrect results.

Division by zero: An empty list or a list containing only None values causes a ZeroDivisionError.

Unsafe type conversion: Values that cannot be converted to float will raise exceptions and crash the function.

2) Fix Implemented

Count only successfully converted numeric values when computing the average.

Skip values that are None or cannot be converted to float.

Handle cases where no valid measurements exist explicitly rather than failing implicitly.

Keep behavior predictable and focused on correctness.

Corrected implementation is provided in correct_task3.py.

3) Explanation Review & Rewrite

Corrected Explanation

This function computes the average of valid measurements by ignoring None values and entries that cannot be converted to numeric form. Only successfully converted values are included in both the sum and the count. If no valid measurements are found, the function handles the situation explicitly instead of producing an incorrect result or crashing.

4) Final Judgment

Decision: Request Changes

Justification: The original implementation contains a fundamental averaging bug and lacks safeguards against invalid data. The corrected version ensures accurate results and safer behavior with mixed input.

Confidence & unknowns: High confidence in the issues identified. Whether invalid values should be skipped or reported as errors depends on downstream data quality requirements.