# Testing, debugging and mutation analysis practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Repair a clamp

`nonnegative(value)`

Return value unchanged when nonnegative and zero otherwise. Use a test on each side of zero to guide the repair.

A boundary case clarifies the rule but might pass on several faulty implementations. Combine it with cases that must increase and preserve the input.

Input `[-3]` → return `0`  
Input `[0]` → return `0`

## 2. Test an interval

`inside(value, lo, hi)`

Return True exactly when lo is less than or equal to value and value is strictly less than hi. Endpoints can coincide.

The two boundaries have different inclusion rules. A test in the middle cannot reveal which endpoints the code accepts.

Input `[2,2,4]` → return `true`  
Input `[4,2,4]` → return `false`

## 3. Locate a mismatch

`first_difference(actual, expected)`

Return the first index at which lists disagree. If one is a proper prefix of the other, return the shorter length. Return None for equal lists.

Checking paired positions alone overlooks unequal lengths. Decide what evidence demonstrates that the complete results match.

Input `[[1,3],[1,2]]` → return `1`  
Input `[[],[]]` → return `null`

## 4. Summarize failed cases

`failures(rows)`

Each row is [name, actual, expected]. Return names of failed comparisons in order using ordinary Python equality. Duplicate names remain separate.

Retaining names gives a developer a starting point for investigation. A count alone cannot identify which behavior needs attention.

Input `[[["a",1,1],["b",2,4]]]` → return `["b"]`  
Input `[[]]` → return `[]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
