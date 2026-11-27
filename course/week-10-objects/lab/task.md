# Bank account simulator

A bank training desk replays operations against an individual account. Opening balances are nonnegative integer cents. Deposits and withdrawals require strictly positive integer cents. Withdrawals cannot exceed the current balance. Rejections preserve both balance and history. Use an Account class to keep these invariants together and expose the following JSON-friendly observations. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Closing balance

`closing(start, actions)`

Run the account from start through [operation, amount] pairs and return its final balance. Operation is deposit or withdraw.

Validate the operation before changing balance. A transaction rejected for lack of funds has no effect on later decisions.

Input `[10,[["deposit",5],["withdraw",4]]]` → return `11`  
Input `[0,[]]` → return `0`

## 2. Acceptance decisions

`decisions(start, actions)`

Return one boolean per attempted operation, in order. A withdrawal of exactly the available balance succeeds.

Record a rejection as an explicit decision. Omitting it would shift the association between inputs and results.

Input `[2,[["withdraw",2],["withdraw",1]]]` → return `[true,false]`  
Input `[0,[["deposit",0]]]` → return `[false]`

## 3. Accepted history

`balances(start, actions)`

Return balances after accepted operations only. Exclude the opening balance and every rejected operation.

The account owns this history. Independent simulations should never inherit transactions from an earlier customer.

Input `[2,[["withdraw",3],["deposit",1]]]` → return `[3]`  
Input `[0,[]]` → return `[]`


## Implementation contract

Account(start) exposes balance and history. Its apply(operation, amount) method returns True on acceptance and False on rejection. Build the three public functions by constructing a fresh Account and replaying the actions. The grader observes behavior through those functions.

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
