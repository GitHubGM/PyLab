# Library circulation desk

The campus library loans ordinary books but keeps reference items on site. A catalogue maps unique codes to book or reference. Initially all books are available. Replay actions given as [borrow or return, code]. Unknown codes, reference loans, duplicate borrows and returns of available items are rejected. The circulation desk must keep its catalogue and item policies consistent. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Circulation events

`events(catalog, actions)`

Return booleans for all actions in order. Accept a borrow only for an available book and a return only for a checked-out book.

A rejection can have different causes. The public result is the same boolean while the desk's internal state remains valid.

Input `[{"a":"book"},[["borrow","a"],["borrow","a"]]]` → return `[true,false]`  
Input `[{},[["return","x"]]]` → return `[false]`

## 2. Available books

`available(catalog, actions)`

Return sorted codes for lendable books still available after all actions. Exclude reference items.

A reference item can be physically present and still not be lendable. Keep the policy question separate from physical availability.

Input `[{"a":"book","r":"reference"},[]]` → return `["a"]`  
Input `[{},[]]` → return `[]`

## 3. Outstanding loans

`outstanding(catalog, actions)`

Return the number of books currently checked out. Count final state, not the total number of successful borrow events.

A later return cancels an outstanding loan while leaving the original event in the audit history. These two measures answer different questions.

Input `[{"a":"book"},[["borrow","a"]]]` → return `1`  
Input `[{},[]]` → return `0`


## Implementation contract

Implement Item.lendable() and a Reference subclass that overrides it. Compose a Desk with independent item instances and implement Desk.apply(action, code). Use the three required adapter functions to report the desk's observable behavior.

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
