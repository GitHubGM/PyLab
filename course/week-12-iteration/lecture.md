# Iterators, generators and decorators

A stream of measurements can be larger than the collection a program wants to retain. A pipeline can read one observation, transform it and pass it onward. From the outside a loop still looks familiar. Internally the loop asks an iterator for one next item at a time. A generator is a convenient way to implement that protocol while writing ordinary sequential code. A decorator changes the behavior seen by callers of a function. Combining these ideas requires careful attention to when a calculation actually happens.

## Learning objectives

- Distinguish an iterable from its iterator
- Explain consumption and exhaustion
- Yield values while retaining local state
- Wrap a function without losing its return value
- Compose lazy stages and materialize only the final result

## Ask for the next item

Calling iter on an iterable produces an iterator. Each successful next call consumes one item. A default supplied to next lets you observe exhaustion without raising an exception. The original list remains available for a new, independent iteration.

```python
values = [3, 7]
it = iter(values)
print(next(it), next(it), next(it, 'end'))
```

The default is returned only after all items have been consumed. Passing the same iterator to a second consumer starts at its current position.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Suspend a function

A function containing yield returns a generator object when called. Its body runs as values are requested, pausing at each yield. Local variables retain the values they had at the pause.

```python
def steps(n):
    for k in range(n):
        yield k * 2
stream = steps(3)
print(next(stream), list(stream))
```

The first value is consumed separately. The list contains only the remaining values. Printing a generator object itself does not enumerate its contents.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Separate stages

A producer can supply values directly to a filtering stage. A generator expression describes a transformation without immediately creating a list. Materialize at the boundary where a caller really needs a collection.

```python
raw = iter([1, -2, 3])
positive = (x for x in raw if x > 0)
squares = (x*x for x in positive)
print(list(squares))
```

The filter sees values before the squaring operation. Squaring first would turn negative inputs positive and change which observations survive.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Decorate a calculation

A decorator receives a callable and returns a replacement callable. A wrapper can use the original result in a further calculation. The at sign applies the decorator once when the function is defined.

```python
def doubled(fn):
    def wrapper(x):
        return 2 * fn(x)
    return wrapper
@doubled
def increment(x):
    return x + 1
print(increment(3))
```

The original function returns four and the wrapper doubles it. Doubling the input before calling the original function would give a different result.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Yield bounded groups

Batching collects a limited number of inputs before emitting a group. A final partial group needs an explicit policy. Replacing the batch after yielding prevents subsequent changes from mutating a group already seen by the caller.

```python
def pairs(values):
    group = []
    for x in values:
        group.append(x)
        if len(group) == 2:
            yield group
            group = []
    if group:
        yield group
print(list(pairs([1, 2, 3])))
```

The final group contains a single observation. Clearing a shared list in place after yielding it can erase data a downstream consumer has retained.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## From examples to exercises

### Consume a prefix

Use an iterator to return up to n values as a list. Nonnegative n can exceed the number of available values. Exhaustion is normal. A prefix consumer should never require more successful next calls than the source can provide.

A worked call to `take` supplies `[[1,2,3],2]` and should produce `[1,2]`. Compare it with `[[],3]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Generate cumulative sums

Write a generator yielding the cumulative sum after each input. Return its materialized values through running. A generator can remember the current sum without retaining every previous input. The adapter creates a list for comparison.

A worked call to `running` supplies `[[2,-1,3]]` and should produce `[2,1,4]`. Compare it with `[[]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Decorate an operation

Write a decorator that adds offset to the returned value of a function. Apply it to squaring and return the decorated results for all values. The offset is applied to each result. Applying it to the argument instead would change the order of calculation.

A worked call to `shifted` supplies `[[2,-3],1]` and should produce `[5,10]`. Compare it with `[[],4]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Window pairs

Yield adjacent pairs without revisiting the source. Return a list of two-element lists through the adapter. Fewer than two values give no pairs. A moving pair needs just one retained predecessor. The same iterator supplies both the first observation and each successor.

A worked call to `neighbors` supplies `[[1,3,5]]` and should produce `[[1,3],[3,5]]`. Compare it with `[[]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Sensor data processing pipeline

A sensor feed mixes numeric text with missing readings. Build stages for parsing valid integers, filtering by a lower bound and emitting bounded batches. A reporting adapter returns plain lists for the course grader. Preserve encounter order and never invent a reading to fill a partial batch. Inputs use decimal integer strings accepted by int.

Return integers from accepted tokens in order. Skip tokens that cannot be converted, preserving valid zero and signed readings. Parsing should happen before numerical comparisons. Comparing raw strings can order numbers by spelling rather than magnitude.

Return parsed integers greater than or equal to low, preserving arrival order. The boundary itself is valid. Bad readings cannot pass the filter simply because they resemble missing or zero values.

Return selected integers grouped in lists of positive size, retaining the final shorter group. An empty selection yields no groups. Emit a trailing group only when it contains data. A final empty group changes the number of batches even if no observation is lost.

## Worked investigation

For a live stream the distinction between construction and consumption is observable. Imagine a station that sends a reading once per minute. Constructing the parsing stage should return immediately, even though the first reading has not arrived. A report requesting only the first batch can finish after enough accepted readings arrive. An implementation that consumes the entire source before yielding its first result cannot finish on an unbounded stream. In the course tests the inputs are finite so a run has a well-defined endpoint, but tracing the point of first output still reveals whether the stages support the intended use.

## Common mistakes

- A second consumer of the same iterator starts after values consumed by the first.
- Turning a stream into a list before filtering defeats the memory benefit of processing it incrementally.
- Returning one item from a generator ends it. Yield when more observations should follow.
- Applying a decorator's adjustment before calling the wrapped function can change the mathematical operation.
- Appending the same mutable batch repeatedly can leave every output group referring to the final contents.

## Summary

Iteration describes a stateful process of obtaining the next value. Generators express that process with ordinary local variables and yield points. An effective pipeline gives each stage one job and chooses the point of materialization deliberately. A parsing stage can skip invalid input, a filtering stage can enforce a threshold and a batching stage can bound the number of retained observations. Decorators act at a different boundary, wrapping callable behavior. Trace the order of transformations with values for which reversing two stages changes the answer.

## Self-check questions

1. What state does an iterator retain?
2. When does the body of a generator first run?
3. Why can a second list conversion of a generator be empty?
4. Where should a wrapper apply an offset to the original result?
5. What can happen if a producer clears a batch after yielding it?
