# Dictionaries, sets and grouped records practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Count labels

`frequencies(labels)`

Return a mapping from every observed string to its occurrence count. Case matters and the empty string is a valid key.

A count records multiplicity. Replacing each value with one records presence only and loses repeated observations.

Input `[["a","a","b"]]` → return `{"a":2,"b":1}`  
Input `[[]]` → return `{}`

## 2. Common codes

`shared(left, right)`

Return the sorted list of distinct strings appearing in both inputs. Sorting follows Python string ordering.

Deduplicate before reporting the overlap. Sorting at the output boundary creates a predictable interface.

Input `[["b","a"],["b","b"]]` → return `["b"]`  
Input `[[],["x"]]` → return `[]`

## 3. Group names

`by_room(rows)`

Each row is a pair of room and name. Return a mapping from room to the names encountered in that room, retaining order and duplicates.

The grouping key selects a collection. Each collection has its own order, even when rows for several rooms are interleaved.

Input `[[["A","Jo"],["B","Li"],["A","Mo"]]]` → return `{"A":["Jo","Mo"],"B":["Li"]}`  
Input `[[]]` → return `{}`

## 4. Winning keys

`leaders(counts)`

Return all keys with the greatest numeric value in sorted order. Return an empty list when no keys exist.

A maximum may belong to several keys. Find the winning value and then select all the keys associated with it.

Input `[{"b":2,"a":2,"c":1}]` → return `["a","b"]`  
Input `[{}]` → return `[]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
