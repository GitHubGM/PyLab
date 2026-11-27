# Setup, variables and everyday calculations practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Basket subtotal

`subtotal(price, quantity)`

Return the numeric cost of quantity identical units at price each. Prices and quantities are nonnegative. Do not add tax or round the result.

Quantity is a count and price is a cost per unit. Their product has the units of money, which provides an independent check on your operation.

Input `[3,4]` → return `12`  
Input `[4.5,0]` → return `0`

## 2. Elapsed minutes

`elapsed(hours, minutes)`

Convert nonnegative whole hours and extra minutes to one total number of minutes. Extra minutes may exceed 59.

Compute the contribution of the hours before adding the minutes. An extra sixty minutes contributes exactly as much as one more hour.

Input `[1,15]` → return `75`  
Input `[0,0]` → return `0`

## 3. Share a bill

`share(total, people)`

Return an equal numeric share of a nonnegative total. The number of people is a positive integer. Keep fractional amounts for the caller.

Arithmetic division is the operation needed here. A whole-number quotient loses information when a bill cannot be split into equal integer amounts.

Input `[15,2]` → return `7.5`  
Input `[0,3]` → return `0`

## 4. Format a reading

`reading(sensor, value)`

Return the sensor name, a space, an equals sign, a space, and the value with exactly two decimal places. Preserve the sensor name as supplied.

The display contract includes spaces and trailing zeros. Use one format expression so the caller receives text that can be inserted directly into a report.

Input `["A",3]` → return `"A = 3.00"`  
Input `["East",0]` → return `"East = 0.00"`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
