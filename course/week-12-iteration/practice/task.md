# Iterators, generators and decorators practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Consume a prefix

`take(values, n)`

Use an iterator to return up to n values as a list. Nonnegative n can exceed the number of available values.

Exhaustion is normal. A prefix consumer should never require more successful next calls than the source can provide.

Input `[[1,2,3],2]` → return `[1,2]`  
Input `[[],3]` → return `[]`

## 2. Generate cumulative sums

`running(values)`

Write a generator yielding the cumulative sum after each input. Return its materialized values through running.

A generator can remember the current sum without retaining every previous input. The adapter creates a list for comparison.

Input `[[2,-1,3]]` → return `[2,1,4]`  
Input `[[]]` → return `[]`

## 3. Decorate an operation

`shifted(values, offset)`

Write a decorator that adds offset to the returned value of a function. Apply it to squaring and return the decorated results for all values.

The offset is applied to each result. Applying it to the argument instead would change the order of calculation.

Input `[[2,-3],1]` → return `[5,10]`  
Input `[[],4]` → return `[]`

## 4. Window pairs

`neighbors(values)`

Yield adjacent pairs without revisiting the source. Return a list of two-element lists through the adapter. Fewer than two values give no pairs.

A moving pair needs just one retained predecessor. The same iterator supplies both the first observation and each successor.

Input `[[1,3,5]]` → return `[[1,3],[3,5]]`  
Input `[[]]` → return `[]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
