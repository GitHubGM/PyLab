# Inheritance and composition

A lending desk manages books and reference materials. Both have titles and identifiers, but the loan policies differ. The desk itself contains a collection of items and tracks their availability. These two relationships deserve different representations. Inheritance can express that one kind of item supports the operations promised by a more general item. Composition expresses that a desk uses other objects to carry out its work. Choose a relationship because it matches behavior a caller needs, rather than because two classes happen to store a similar field.

## Learning objectives

- Override an inherited method while preserving its contract
- Extend initialization with super
- Predict dynamic method dispatch
- Compose a service from collaborating objects
- Keep policy and changing availability separate

## Reuse a common interface

A base class can give callers a stable method name. A subclass supplies specialized behavior behind that same name. The caller can then work with a collection of objects without branching on each object's class.

```python
class Item:
    def days(self):
        return 7
class ShortLoan(Item):
    def days(self):
        return 2
print([item.days() for item in [Item(), ShortLoan()]])
```

Calling days dispatches through the actual object. Returning text from the subclass when callers expect a number would break the shared agreement.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Initialize a specialization

A subclass may need additional state while sharing the initialization rules of its base class. Calling super delegates to the inherited implementation in the method resolution order. Keep the responsibility for each field clear.

```python
class Named:
    def __init__(self, name):
        self.name = name
class Shelf(Named):
    def __init__(self, name, room):
        super().__init__(name)
        self.room = room
print(Shelf('Reference', 'B').name)
```

The inherited field is available after initialization. Overriding the initializer without delegating can leave attributes absent until a later method tries to read them.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Polymorphic queries

A collection can contain different objects that respond to the same query. A query should preserve its meaning across implementations, even when the answer changes. The caller can select an action from the returned value.

```python
class Loan:
    def available(self):
        return True
class Display(Loan):
    def available(self):
        return False
print(sum(item.available() for item in [Loan(), Display()]))
```

Exactly one object permits borrowing. Checking class names in every caller would spread policy across the program and complicate later extensions.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Compose a collection

A catalogue contains items. It does not behave like one item. A mapping inside a catalogue can provide lookup by identifier while hiding the storage choice from callers.

```python
class Catalog:
    def __init__(self, titles):
        self.titles = dict(titles)
    def title(self, code):
        return self.titles.get(code)
print(Catalog([('B1','Python')]).title('B1'))
```

The identifier selects an entry without implying an order. Keeping a private copy prevents later edits to the original input from unexpectedly changing the catalogue.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Track a transition

Borrow and return are state transitions. A repeated transition can be invalid even though the item exists. Decide which state a rejected action should leave behind and test the next action as well as the rejection itself.

```python
available = {'B1': True}
for event in ['borrow', 'borrow', 'return']:
    wanted = event == 'return'
    accepted = available['B1'] != wanted
    if accepted:
        available['B1'] = wanted
    print(accepted, available['B1'])
```

A repeated borrow fails and the subsequent return succeeds. A failed operation should preserve the current availability rather than silently reversing it.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## From examples to exercises

### Policy duration

Return 14 for a book, 3 for a magazine and zero for reference material. Kind is one of book, magazine or reference. An inherited query can have a different numeric answer for each item type while retaining a single return type.

A worked call to `loan_days` supplies `["book"]` and should produce `14`. Compare it with `["reference"]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Price a late item

Return the late fee after days since checkout. Book and magazine charge two units per day beyond their loan period, reference items have zero fee. Days are nonnegative. Reuse the duration policy. Copying thresholds into the fee calculation makes a later policy change harder to apply consistently.

A worked call to `late_fee` supplies `["book",15]` and should produce `2`. Compare it with `["magazine",3]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Compose labels

Return the title for each requested code using the supplied catalogue mapping. Use None when the code is absent. Preserve request order. A lookup result exists for every request, even when the requested item is missing. Skipping missing codes would change positions.

A worked call to `titles` supplies `[{"a":"Atlas"},["a","x"]]` and should produce `["Atlas",null]`. Compare it with `[{},[]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Policy inventory

Given [code, kind] rows with unique codes, return sorted codes whose loan duration is positive. Ask the policy whether an item can leave the library. The resulting list describes eligibility before any item has been checked out.

A worked call to `lendable` supplies `[[["a","reference"],["b","book"]]]` and should produce `["b"]`. Compare it with `[[]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Library circulation desk

The campus library loans ordinary books but keeps reference items on site. A catalogue maps unique codes to book or reference. Initially all books are available. Replay actions given as [borrow or return, code]. Unknown codes, reference loans, duplicate borrows and returns of available items are rejected. The circulation desk must keep its catalogue and item policies consistent.

Return booleans for all actions in order. Accept a borrow only for an available book and a return only for a checked-out book. A rejection can have different causes. The public result is the same boolean while the desk's internal state remains valid.

Return sorted codes for lendable books still available after all actions. Exclude reference items. A reference item can be physically present and still not be lendable. Keep the policy question separate from physical availability.

Return the number of books currently checked out. Count final state, not the total number of successful borrow events. A later return cancels an outstanding loan while leaving the original event in the audit history. These two measures answer different questions.

## Common mistakes

- Overriding an initializer without setting the inherited fields can delay failure until the next query.
- Returning an unrelated type from an overridden method breaks callers that use a common interface.
- Treating a catalogue as an individual item confuses ownership with specialization. Put items inside the catalogue.
- A physically present reference item still fails a lending request. Check lending policy as well as current state.
- Counting successful borrows alone leaves returned books permanently in the outstanding total.

## Extending circulation policy

Imagine adding an overnight loan that is available to researchers only. Decide which object owns information about the reader and which object owns the lending rule. A catalogue lookup should still work without knowing how either rule is implemented. Use this separation to explain where you would make the change.

## Summary

Inheritance expresses a shared interface with specialized behavior. Composition puts independently meaningful objects together to implement a service. An item can answer whether its type allows lending, while the desk locates the item and coordinates a checkout transition. A reference item and a borrowed book can both be unavailable for different reasons. Preserve those reasons in the model even when the immediate public result is the same boolean. This makes later queries about inventory and outstanding loans consistent with the full history.

## Self-check questions

1. Which contract must an overriding method preserve?
2. Why delegate common initialization to the base class?
3. When does a catalogue contain another object?
4. What distinguishes a book that is unavailable from a reference item?
5. Can two different event histories produce the same final inventory?

