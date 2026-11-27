# Travel expense toolkit

A travel coordinator reconciles expenses before an allowance is issued. Write independent helpers for currency conversion, capped reimbursement and totals by category. All monetary inputs are in whole minor units unless an explicit conversion rate introduces a fraction. No tax or rounding rule is implicit. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Exchange amount

`exchange(amount, rate=1)`

Return amount times the exchange rate. The default rate is one, including when amount is zero.

Multiplication assumes the rate is expressed in destination units per source unit. Name the direction in any report that uses the helper.

Input `[12,2]` → return `24`  
Input `[8]` → return `8`

## 2. Claim allowance

`allowance(amounts, limit)`

Return the smaller of the nonnegative limit and the sum of nonnegative claim amounts. An empty claim returns zero.

Apply the cap to the whole claim. Capping each individual line and then adding can exceed the approved allowance.

Input `[[2,5],10]` → return `7`  
Input `[[],8]` → return `0`

## 3. Group claim totals

`category_totals(entries)`

Each entry is [category, amount]. Sum amounts by category and return a dictionary, preserving categories whose final total is zero. Refund amounts can be negative.

A refund changes the amount without erasing the fact that a category appeared. Grouping answers a different question from limiting the entire claim.

Input `[[["rail",7],["rail",2]]]` → return `{"rail":9}`  
Input `[[]]` → return `{}`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
