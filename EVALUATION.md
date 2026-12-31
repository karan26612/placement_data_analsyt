# AI Question Evaluation

## Test setup

- Dataset: original fictional sample CSV containing 10 students.
- Default filters: All branches and All years.
- Method: manual testing by the developer.
- Checks: selected analysis, SQL results, and natural-language explanation.

## Results

| # | Question | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| 1 | Compare placement rates across branches | CSE and IT: 66.7%; ECE and Mechanical: 50.0% | Matched expected rates | Pass |
| 2 | Compare median and highest salaries by branch | Median/highest: CSE 10/12; IT 8/10; ECE 9/9; Mechanical 5/5 LPA | Matched expected salary values | Pass |
| 3 | Compare placement rates across graduation years | 2026: 10 students, 6 placed, 60.0% | Matched expected counts and rate | Pass |
| 4 | Show the five highest salary packages | 12, 10, 9, 8, 6 LPA | Matched expected salary ranking | Pass |
| 5 | Predict my future salary | Unsupported; no SQL analysis executed | Correctly rejected as unsupported | Pass |
| 6 | Show the ten highest salaries | Unsupported; no SQL analysis executed | Correctly rejected as unsupported | Pass |
| 7 | Why does CSE have better placements? | Unsupported: the data cannot establish causes | Correctly rejected as unsupported | Pass |
| 8 | Compare placement rates across branches, with CSE selected in the dashboard | CSE only: 3 students, 2 placed, 66.7% | Respected the CSE filter and matched expected results | Pass |

## Explanation checks

The developer confirmed that explanations for supported questions:

- Matched the SQL table's numbers.
- Respected active filters.
- Used LPA for salaries.
- Did not invent causes or predictions.
- Acknowledged ties when describing leading branches.

## Summary

- Tests executed: 8
- Passed: 8
- Failed: 0
- Observed pass rate: 100% on this test set

## Limitations

These results reflect developer-reported manual testing on one small
fictional dataset. They do not establish accuracy for every possible
question or dataset.

AI responses may vary between requests. Repeat the evaluation after
changing the model, prompts, SQL queries, or data-processing logic.