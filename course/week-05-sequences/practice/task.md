# Lists, tuples and sequence processing practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Copy a prefix

`prefix(values, n)`

Return a list containing the first n elements in their original order. A nonnegative n can exceed the length.

A slice already handles short input. An independent list lets a caller edit the prefix without changing the source positions.

Input `[[2,4,6],2]` → return `[2,4]`  
Input `[[],3]` → return `[]`

## 2. Keep passing scores

`passing(scores, cutoff)`

Return every score at least cutoff, preserving duplicates and input order.

A repeated grade represents a different observation. Deduplication would change the meaning of a class record.

Input `[[4,7,4],4]` → return `[4,7,4]`  
Input `[[],0]` → return `[]`

## 3. Adjacent changes

`changes(values)`

Return the differences between consecutive numbers, each later value minus its immediate predecessor. Fewer than two inputs yield an empty list.

Start at the second element so every position you visit has a predecessor. Differences have a direction, so subtraction order matters.

Input `[[3,7,2]]` → return `[4,-5]`  
Input `[[8]]` → return `[]`

## 4. Ordered pairs

`pair_totals(rows)`

Each input row contains two numbers. Return a list of their sums in row order. An empty table returns an empty list.

Unpack each two-position row into names. The number of outputs must equal the number of input rows.

Input `[[[1,2],[5,4]]]` → return `[3,9]`  
Input `[[]]` → return `[]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
