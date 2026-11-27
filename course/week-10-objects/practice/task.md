# Classes, methods and independent state practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Name a device

`device_label(name, serial)`

Build a label combining name and serial with one hyphen. Model a device using an instance whose attributes describe each component.

An observation can be computed from attributes. Keeping the label as a derived value prevents a stale duplicate of the underlying fields.

Input `["meter",2]` → return `"meter-2"`  
Input `["A",0]` → return `"A-0"`

## 2. Tick a counter

`ticks(start, steps)`

Initialize a counter at start. Increment it once for each of the nonnegative number of steps. Return the values after each increment.

Record a value after each update. This sequence makes an accidental reset between calls visible.

Input `[3,2]` → return `[4,5]`  
Input `[0,0]` → return `[]`

## 3. Independent counters

`two_counters(start, turns)`

Create two counters beginning at start. Each A or B in turns increments only its named counter. Return the two final values in A, B order.

Two counters can have equal values and still be independent. A trace with only one counter receiving updates is especially revealing.

Input `[0,"ABA"]` → return `[2,1]`  
Input `[1,""]` → return `[1,1]`

## 4. Inspect a ledger

`ledger_trace(start, changes)`

Track signed integer changes with a mutable counter-like object. Return the balance after each change. A zero change still produces an observation.

A history of balances is different from a history of changes. Each output reports the cumulative effect through that operation.

Input `[3,[2,-1]]` → return `[5,4]`  
Input `[0,[]]` → return `[]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
