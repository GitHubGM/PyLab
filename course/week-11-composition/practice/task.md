# Inheritance and composition practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Policy duration

`loan_days(kind)`

Return 14 for a book, 3 for a magazine and zero for reference material. Kind is one of book, magazine or reference.

An inherited query can have a different numeric answer for each item type while retaining a single return type.

Input `["book"]` → return `14`  
Input `["reference"]` → return `0`

## 2. Price a late item

`late_fee(kind, days)`

Return the late fee after days since checkout. Book and magazine charge two units per day beyond their loan period, reference items have zero fee. Days are nonnegative.

Reuse the duration policy. Copying thresholds into the fee calculation makes a later policy change harder to apply consistently.

Input `["book",15]` → return `2`  
Input `["magazine",3]` → return `0`

## 3. Compose labels

`titles(catalog, codes)`

Return the title for each requested code using the supplied catalogue mapping. Use None when the code is absent. Preserve request order.

A lookup result exists for every request, even when the requested item is missing. Skipping missing codes would change positions.

Input `[{"a":"Atlas"},["a","x"]]` → return `["Atlas",null]`  
Input `[{},[]]` → return `[]`

## 4. Policy inventory

`lendable(items)`

Given [code, kind] rows with unique codes, return sorted codes whose loan duration is positive.

Ask the policy whether an item can leave the library. The resulting list describes eligibility before any item has been checked out.

Input `[[["a","reference"],["b","book"]]]` → return `["b"]`  
Input `[[]]` → return `[]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
