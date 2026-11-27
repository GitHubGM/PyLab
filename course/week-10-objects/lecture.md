# Classes, methods and independent state

A bank teller can work with two accounts that have the same balance but belong to different customers. Each account needs its own transaction history and its own balance. A collection of unrelated variables can represent those values, yet the relationship between them becomes easy to lose. A class gives a name to a kind of object and groups the operations that preserve its rules. An instance is one particular object with a particular history. This week you will trace state across method calls and translate that trace into JSON-friendly observations.

## Learning objectives

- Construct separate instances with their own attributes
- Explain how self identifies the receiving instance
- Distinguish a state change from a returned observation
- Maintain a nonnegative balance through operations
- Test a sequence of method calls through observable results

## Create an instance

A class defines a way to create objects. Its initializer receives the new instance as self and records the information needed later. Initializing attributes in one place helps readers discover what state an object owns.

```python
class Meter:
    def __init__(self, start):
        self.value = start
meter = Meter(3)
print(meter.value)
```

The local parameter start disappears after construction, while the attribute value remains available. A local assignment without self would not initialize the object's attribute.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Methods observe a receiver

A method called through an instance automatically receives that instance as its first argument. A query method describes current state without changing it. Two invocations can return different answers when another method has changed the object in between.

```python
class Tag:
    def __init__(self, code):
        self.code = code
    def display(self):
        return self.code.upper()
print(Tag('north').display())
```

The same method works for every code because it reads the receiving object. Storing the code in a global variable would make different tags interfere.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Update one instance

A command method can change the object's state. Specify whether it returns the new value or simply performs the change. Test that contract through two successive calls, since a method can appear correct on its first call while failing to retain the update.

```python
class Counter:
    def __init__(self):
        self.n = 0
    def tick(self):
        self.n += 1
        return self.n
c = Counter()
print(c.tick(), c.tick())
```

The results are one and two. Recreating the counter before every call would give two ones and hide the importance of state.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Independent mutable attributes

A list used for the history of one object should be created for that object. Assigning one list as a class attribute can give every instance the same history. Construct two objects and update only one to expose the difference.

```python
class Basket:
    def __init__(self):
        self.items = []
a, b = Basket(), Basket()
a.items.append('pen')
print(a.items, b.items)
```

The second basket stays empty. The example distinguishes two equal initial values from two names referring to the same mutable object.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Protect a state rule

A method that rejects an operation should leave the object in a defined state. Check all prerequisites before assigning a new balance. Returning a boolean lets the caller distinguish acceptance from rejection without decoding a message.

```python
class SeatPool:
    def __init__(self, seats):
        self.seats = seats
    def take(self, n):
        if n <= 0 or n > self.seats:
            return False
        self.seats -= n
        return True
pool = SeatPool(2)
print(pool.take(3), pool.seats)
```

A rejected request leaves two seats. Mutating first and attempting to undo the operation afterwards invites partial updates in more complex objects.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## From examples to exercises

### Name a device

Build a label combining name and serial with one hyphen. Model a device using an instance whose attributes describe each component. An observation can be computed from attributes. Keeping the label as a derived value prevents a stale duplicate of the underlying fields.

A worked call to `device_label` supplies `["meter",2]` and should produce `"meter-2"`. Compare it with `["A",0]`, for which the contract gives `"A-0"`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Tick a counter

Initialize a counter at start. Increment it once for each of the nonnegative number of steps. Return the values after each increment. Record a value after each update. This sequence makes an accidental reset between calls visible.

A worked call to `ticks` supplies `[3,2]` and should produce `[4,5]`. Compare it with `[0,0]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Independent counters

Create two counters beginning at start. Each A or B in turns increments only its named counter. Return the two final values in A, B order. Two counters can have equal values and still be independent. A trace with only one counter receiving updates is especially revealing.

A worked call to `two_counters` supplies `[0,"ABA"]` and should produce `[2,1]`. Compare it with `[1,""]`, for which the contract gives `[1,1]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Inspect a ledger

Track signed integer changes with a mutable counter-like object. Return the balance after each change. A zero change still produces an observation. A history of balances is different from a history of changes. Each output reports the cumulative effect through that operation.

A worked call to `ledger_trace` supplies `[3,[2,-1]]` and should produce `[5,4]`. Compare it with `[0,[]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Bank account simulator

A bank training desk replays operations against an individual account. Opening balances are nonnegative integer cents. Deposits and withdrawals require strictly positive integer cents. Withdrawals cannot exceed the current balance. Rejections preserve both balance and history. Use an Account class to keep these invariants together and expose the following JSON-friendly observations.

Run the account from start through [operation, amount] pairs and return its final balance. Operation is deposit or withdraw. Validate the operation before changing balance. A transaction rejected for lack of funds has no effect on later decisions.

Return one boolean per attempted operation, in order. A withdrawal of exactly the available balance succeeds. Record a rejection as an explicit decision. Omitting it would shift the association between inputs and results.

Return balances after accepted operations only. Exclude the opening balance and every rejected operation. The account owns this history. Independent simulations should never inherit transactions from an earlier customer.

## Common mistakes

- A balance assigned to a local variable in the initializer disappears when initialization returns. Store persistent state on self.
- A history declared once on the class can mix the activity of separate accounts.
- Recording an attempted withdrawal before checking funds creates a history entry for a rejected transaction.
- A method that prints the new balance leaves its caller without a numeric return value.
- Passing a test for one deposit says little about state retention. Follow it with a dependent withdrawal on the same instance.

## Summary

An object groups a particular state with the operations that maintain it. An account's balance, accepted history and acceptance decisions describe different aspects of a single replay. Define validation before mutation so a rejected operation leaves the account consistent. Instantiate two accounts when checking independence, then compare results from different sequences on the same opening balance. The public adapter functions let the grader inspect ordinary numbers and lists while the object remains responsible for the rules that make those observations consistent.

## Self-check questions

1. What does the initializer store for later use?
2. How is self supplied to a method?
3. What observations separate two independent objects from two names for one object?
4. Which state changes should follow a rejected withdrawal?
5. What information does a decision trace retain that final balance does not?
