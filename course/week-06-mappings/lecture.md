# Dictionaries, sets and grouped records

A stockroom receives repeated records about the same item. The order of the deliveries matters for auditing, while the current quantity depends on their combined effect. A dictionary lets the program look up a quantity by product code. A set answers a different question: whether a code has appeared at all. Both structures replace repeated searching with a direct expression of the question being asked. Choose the structure from the information you must preserve. A set cannot tell you how many times a delivery arrived.

## Learning objectives

- Choose stable dictionary keys
- Count occurrences without losing repetitions
- Use sets to express membership and overlap
- Group rows by a shared attribute
- Apply inventory updates in their recorded order

## From a name to a value

A dictionary maps a key to a value. A product code can remain stable while the quantity changes. Look up by the identifier rather than by a position that may change when the stockroom reorganizes a shelf.

```python
stock = {'pen': 3, 'pad': 2}
stock['pen'] += 1
print(stock['pen'])
```

The update replaces the numeric value associated with pen. A direct lookup of an absent key raises an exception; first decide whether absence is expected.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Supply an initial count

Counting starts with an empty mapping. Each observation either introduces a key or increments its existing count. The get method lets both cases use the same arithmetic expression.

```python
counts = {}
for label in ['wet', 'dry', 'wet']:
    counts[label] = counts.get(label, 0) + 1
print(counts)
```

The default zero is used only for an absent key. Calling get by itself does not insert the default into the dictionary.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Unique identities

A set keeps one instance of each distinct hashable value. Convert a sequence into a set when multiplicity no longer matters. Convert back to a sorted list when an interface requires a predictable order.

```python
visits = ['B', 'A', 'B']
unique = set(visits)
print(sorted(unique))
```

Sorting gives a reproducible presentation. A set's iteration order must not be used as a promise about which participant arrived first.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Overlap and difference

It is often easier to describe a question in terms of two groups than as a nested loop. Intersection finds common members, while a difference keeps the members of one group that are absent from the other.

```python
expected = {'pen', 'pad', 'clip'}
seen = {'pad', 'clip'}
print(sorted(expected - seen))
```

The result contains pen. Reversing the operands answers a different question. An empty dictionary literal and an empty set have different spellings.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Build groups of rows

A grouped dictionary can hold a separate list for each category. Create a new list on the first observation of a category. Then append the current row to that category's own list.

```python
groups = {}
for room, item in [('A','pen'), ('B','pad'), ('A','clip')]:
    groups.setdefault(room, []).append(item)
print(groups)
```

The two items in room A keep their arrival order. Reusing a single list as the storage for every room would mix otherwise independent groups.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## From examples to exercises

### Count labels

Return a mapping from every observed string to its occurrence count. Case matters and the empty string is a valid key. A count records multiplicity. Replacing each value with one records presence only and loses repeated observations.

A worked call to `frequencies` supplies `[["a","a","b"]]` and should produce `{"a":2,"b":1}`. Compare it with `[[]]`, for which the contract gives `{}`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Common codes

Return the sorted list of distinct strings appearing in both inputs. Sorting follows Python string ordering. Deduplicate before reporting the overlap. Sorting at the output boundary creates a predictable interface.

A worked call to `shared` supplies `[["b","a"],["b","b"]]` and should produce `["b"]`. Compare it with `[[],["x"]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Group names

Each row is a pair of room and name. Return a mapping from room to the names encountered in that room, retaining order and duplicates. The grouping key selects a collection. Each collection has its own order, even when rows for several rooms are interleaved.

A worked call to `by_room` supplies `[[["A","Jo"],["B","Li"],["A","Mo"]]]` and should produce `{"A":["Jo","Mo"],"B":["Li"]}`. Compare it with `[[]]`, for which the contract gives `{}`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Winning keys

Return all keys with the greatest numeric value in sorted order. Return an empty list when no keys exist. A maximum may belong to several keys. Find the winning value and then select all the keys associated with it.

A worked call to `leaders` supplies `[{"b":2,"a":2,"c":1}]` and should produce `["a","b"]`. Compare it with `[{}]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Stockroom inventory manager

A campus stockroom applies deliveries and withdrawals to an opening inventory. A withdrawal that would make a quantity negative must be rejected as a whole, and later transactions still apply. Report the final quantities and a sorted reorder list. Product codes are strings and quantities are integers.

Return a dictionary of final quantities. Each movement is [code, signed change]. Absent codes start at zero. Ignore changes that would give a negative balance. Accepted zero balances are retained. Process records in order. Combining all changes for a code before checking the balance can allow a later delivery to authorize an earlier unavailable withdrawal.

Return the sorted codes whose quantity is strictly below minimum. Equality satisfies the stock requirement. The threshold is strict. The output is a list of codes rather than a report of how far each item fell below the target.

Return the sum of quantity times unit price over stock codes, treating an absent price as zero. Extra prices do not create stock. Iterate over actual stock and look up each corresponding price. Using the catalogue as the primary list can accidentally count items that were never delivered.

## Common mistakes

- Looking up a new product by indexing raises KeyError before its first movement. Supply the documented opening balance.
- A set of labels cannot recover repeated visits after the duplicates have been discarded.
- Assigning the same mutable list to multiple rooms mixes records across groups. Create each group's collection separately.
- Sorting quantities instead of product codes changes what the reorder report communicates.
- Applying all deliveries before withdrawals can make an earlier invalid withdrawal appear affordable. Replay in recorded order.

## Stock reconciliation

Suppose a delivery and a withdrawal have equal sizes. Compare the two possible orders when opening stock is zero. Only one order can satisfy the policy on overdrawing stock. This experiment explains why an auditor asks for dated movements as well as closing quantities.

## Summary

Mappings associate identities with state, and sets represent membership. A stock balance needs both identity and quantity, so a dictionary fits the question. A list of movements answers a different question and must retain order. For each movement, calculate its candidate balance, decide whether to accept it, then update the mapping. The reporting step can sort codes after all transactions have been processed. This leaves the meaning of the original transactions independent of the order in which the final report presents products.

## Self-check questions

1. What information disappears when a list becomes a set?
2. Why use a dictionary default for a first observation?
3. Which order matters in a transaction history?
4. When should grouped results be sorted?
5. What distinguishes a missing item from an accepted zero balance?

