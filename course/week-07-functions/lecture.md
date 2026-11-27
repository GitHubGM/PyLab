# Functions, parameters and scope

A travel desk performs the same expense calculations on many claims. Repeating a calculation in several places makes a policy change difficult to apply consistently. A named function gives the policy a single location and gives callers a short description of what they need to supply. The important boundary is between information a caller must know and details that can remain inside the calculation. This lesson connects a familiar function header to parameter binding, local names, return values and recursive decomposition.

## Learning objectives

- Distinguish an argument from a parameter
- Trace local variables across two calls
- Design small functions with explicit return values
- Use safe defaults for optional information
- Explain the base case and progress of a recursive call

## A call creates a local context

When a function runs, its parameters are bound to the supplied arguments. Each call starts with its own local bindings. Two calls using the same parameter name need not share a value. Watch the result of calling a calculation twice.

```python
def fee(amount):
    extra = amount * 0.05
    return extra
print(fee(20), fee(60))
```

The intermediate extra belongs to a single call. Printing inside a helper cannot substitute for returning a value when a caller wants to perform more arithmetic.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Defaults define ordinary behavior

A default describes the value to use when a caller omits an argument. A keyword argument can make the purpose of an unusual value clear. Keep default values simple and avoid a mutable collection that can retain changes across calls.

```python
def convert(amount, rate=1):
    return amount * rate
print(convert(12), convert(12, rate=2))
```

The first result uses the default. The second overrides it for one call only. The existence of a default does not remove the parameter from the function's contract.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Compose small calculations

One function can use the value returned by another. Choose names that reveal the units at the boundary. This avoids repeating conversion factors and makes it possible to test each calculation in isolation.

```python
def hours(minutes):
    return minutes / 60
def pay(minutes, rate):
    return hours(minutes) * rate
print(pay(90, 8))
```

One and a half hours at eight units per hour gives twelve. Converting both in the caller and in the helper would introduce the same factor twice.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Local names and mutable values

A parameter is a local name, but a list supplied by the caller is still a shared object. To return a modified list without changing the input, first make a copy. Document any intended mutation explicitly.

```python
def amended(values, value):
    result = values[:]
    result.append(value)
    return result
source = [2]
print(amended(source, 5), source)
```

Both lists begin with two. Only the returned list contains five. A local name by itself does not isolate the contents of a mutable object.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Recursion reduces a problem

A recursive function calls itself on a smaller instance. A base case supplies a result directly. Every other path must move toward a base case. Trace the outstanding operations as well as the decreasing inputs.

```python
def triangular(n):
    if n == 0:
        return 0
    return n + triangular(n - 1)
print(triangular(4))
```

Before the final sum is known, several additions wait for smaller calls. Forgetting to return the recursive result breaks the chain even when all calls terminate.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## From examples to exercises

### Apply a rate

Return amount multiplied by rate. When the caller omits rate, keep the original amount. The default distinguishes an omitted argument from an explicit zero. Testing truthiness would incorrectly replace the latter.

A worked call to `scaled` supplies `[7]` and should produce `7`. Compare it with `[6,0]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Clamp an amount

Return value restricted to the closed interval from low to high. Inputs always satisfy low less than or equal to high. Keeping this boundary rule in a helper avoids changing it independently in several callers.

A worked call to `clamp` supplies `[5,0,8]` and should produce `5`. Compare it with `[-1,0,8]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Sum nested amounts

A value is an integer or a list of values of the same recursive shape. Return the sum of every integer leaf. An empty list contributes zero. Handle an integer before attempting iteration. A nested list is smaller in structural depth even when its integer values are large.

A worked call to `nested_sum` supplies `[[1,[2,3]]]` and should produce `6`. Compare it with `[[]]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Accumulate without mutation

Return a fresh list containing all entries followed by value. Calling the helper must leave the input list available in its previous state. A returned list is a value the caller can keep. A copy of this flat sequence is sufficient for appending one new element.

A worked call to `add_entry` supplies `[[2],4]` and should produce `[2,4]`. Compare it with `[[],0]`, for which the contract gives `[0]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Travel expense toolkit

A travel coordinator reconciles expenses before an allowance is issued. Write independent helpers for currency conversion, capped reimbursement and totals by category. All monetary inputs are in whole minor units unless an explicit conversion rate introduces a fraction. No tax or rounding rule is implicit.

Return amount times the exchange rate. The default rate is one, including when amount is zero. Multiplication assumes the rate is expressed in destination units per source unit. Name the direction in any report that uses the helper.

Return the smaller of the nonnegative limit and the sum of nonnegative claim amounts. An empty claim returns zero. Apply the cap to the whole claim. Capping each individual line and then adding can exceed the approved allowance.

Each entry is [category, amount]. Sum amounts by category and return a dictionary, preserving categories whose final total is zero. Refund amounts can be negative. A refund changes the amount without erasing the fact that a category appeared. Grouping answers a different question from limiting the entire claim.

## Common mistakes

- Using a global total makes independent calls depend on earlier claims. Pass the needed state explicitly.
- Using a mutable default list can carry entries into later calls. Create per-call storage when needed.
- Returning only along one branch produces None on another path. Walk every path from the function header to its result.
- A recursive call on the original structure never reaches a smaller problem. Select a child before recursing.
- Applying an allowance cap separately to each claim line can exceed the cap for the complete claim.

## Summary

A function describes a contract between a caller and a calculation. Parameters explain the inputs, a return value carries the result and local variables hold intermediate work. Composition lets a large calculation reuse small policies with independently testable behavior. Default arguments should represent meaningful ordinary choices. Recursion adds a second obligation: identify the direct base case and explain how every recursive call reduces the remaining problem. In an expense toolkit, a refund, an empty claim and a zero cap provide three useful checks on those contracts.

## Self-check questions

1. Why does print return a different kind of result from a calculation?
2. When is a default argument used?
3. How can a local name still refer to shared data?
4. What shows that recursive processing of a nested list makes progress?
5. Where should an overall reimbursement cap be applied?
