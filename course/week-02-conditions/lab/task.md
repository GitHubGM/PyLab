# Community electricity tariff

A housing cooperative bills each meter in whole energy units. Translate the tiered usage rule and a fixed service fee into a monthly price. The fee waiver is a separate policy decision. The accountant also needs a category name to print on a statement, including for meters with zero usage. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Usage charge

`usage(units)`

For nonnegative units charge 2 per unit through 10 inclusive and 3 per additional unit. Return the numeric usage charge.

Only the excess consumption gets the higher price. Repricing every unit when a meter crosses ten would create an abrupt jump in the bill.

Input `[6]` → return `12`  
Input `[10]` → return `20`

## 2. Monthly bill

`bill(units, waived)`

Return usage charge plus a service fee of 5 unless waived is true. A zero-usage meter still owes the service fee when it is due.

Compute the consumption charge independently of the fee rule. This separation makes it possible to explain every part of the final price.

Input `[8,false]` → return `21`  
Input `[0,true]` → return `0`

## 3. Statement category

`band(units)`

Return idle for zero units, standard for 1 through 10, and high for any larger nonnegative whole number.

The category describes usage, so changing a waiver must not change the category. Two adjacent meter readings test the main tier transition.

Input `[0]` → return `"idle"`  
Input `[10]` → return `"standard"`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
