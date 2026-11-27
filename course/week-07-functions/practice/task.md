# Functions, parameters and scope practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Apply a rate

`scaled(amount, rate=1)`

Return amount multiplied by rate. When the caller omits rate, keep the original amount.

The default distinguishes an omitted argument from an explicit zero. Testing truthiness would incorrectly replace the latter.

Input `[7]` → return `7`  
Input `[6,0]` → return `0`

## 2. Clamp an amount

`clamp(value, low, high)`

Return value restricted to the closed interval from low to high. Inputs always satisfy low less than or equal to high.

Keeping this boundary rule in a helper avoids changing it independently in several callers.

Input `[5,0,8]` → return `5`  
Input `[-1,0,8]` → return `0`

## 3. Sum nested amounts

`nested_sum(value)`

A value is an integer or a list of values of the same recursive shape. Return the sum of every integer leaf. An empty list contributes zero.

Handle an integer before attempting iteration. A nested list is smaller in structural depth even when its integer values are large.

Input `[[1,[2,3]]]` → return `6`  
Input `[[]]` → return `0`

## 4. Accumulate without mutation

`add_entry(entries, value)`

Return a fresh list containing all entries followed by value. Calling the helper must leave the input list available in its previous state.

A returned list is a value the caller can keep. A copy of this flat sequence is sufficient for appending one new element.

Input `[[2],4]` → return `[2,4]`  
Input `[[],0]` → return `[0]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
