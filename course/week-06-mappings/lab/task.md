# Stockroom inventory manager

A campus stockroom applies deliveries and withdrawals to an opening inventory. A withdrawal that would make a quantity negative must be rejected as a whole, and later transactions still apply. Report the final quantities and a sorted reorder list. Product codes are strings and quantities are integers. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Apply movements

`inventory(opening, movements)`

Return a dictionary of final quantities. Each movement is [code, signed change]. Absent codes start at zero. Ignore changes that would give a negative balance. Accepted zero balances are retained.

Process records in order. Combining all changes for a code before checking the balance can allow a later delivery to authorize an earlier unavailable withdrawal.

Input `[{"a":2},[["a",-1],["b",3]]]` → return `{"a":1,"b":3}`  
Input `[{},[["x",-1]]]` → return `{}`

## 2. Reorder list

`reorder(stock, minimum)`

Return the sorted codes whose quantity is strictly below minimum. Equality satisfies the stock requirement.

The threshold is strict. The output is a list of codes rather than a report of how far each item fell below the target.

Input `[{"a":2,"b":4},3]` → return `["a"]`  
Input `[{},5]` → return `[]`

## 3. Value on hand

`worth(stock, prices)`

Return the sum of quantity times unit price over stock codes, treating an absent price as zero. Extra prices do not create stock.

Iterate over actual stock and look up each corresponding price. Using the catalogue as the primary list can accidentally count items that were never delivered.

Input `[{"a":2,"b":1},{"a":3,"b":4}]` → return `10`  
Input `[{"a":2},{}]` → return `0`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
