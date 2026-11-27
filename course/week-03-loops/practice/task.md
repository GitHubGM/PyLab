# Loops and accumulated results practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Inclusive total

`sum_to(n)`

Return the sum of the integers from 1 through n. For nonnegative n equal to zero the sum is zero.

After processing a value the accumulator should equal the total up to that value. The empty sum gives the correct initial state.

Input `[4]` → return `10`  
Input `[0]` → return `0`

## 2. Count even turns

`even_count(n)`

Return how many even positive integers occur from 1 through n inclusive. The input is a nonnegative integer.

Keep zero out of the candidate turns. It is even, but it falls outside the interval specified by the game.

Input `[5]` → return `2`  
Input `[0]` → return `0`

## 3. Multiply rewards

`reward(n)`

Return the product of integers from 1 to n inclusive. An empty product is one, and n is nonnegative.

A product needs a different starting value from a sum. Starting at zero would erase every later factor.

Input `[4]` → return `24`  
Input `[0]` → return `1`

## 4. Reach a threshold

`days(target, daily)`

Return how many whole days are needed to reach at least target points, starting at zero and earning a positive daily amount. Target is nonnegative.

Reaching a threshold and crossing it both end the count. Identify one case that lands exactly on the target and one that overshoots.

Input `[10,3]` → return `4`  
Input `[0,2]` → return `0`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
