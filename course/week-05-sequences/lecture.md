# Lists, tuples and sequence processing

An instructor has a row of scores and wants the highest score, the middle score and a list of students who met a threshold. A single average cannot answer all three questions. A sequence retains individual observations and their order. Choosing a list allows changes, while a tuple expresses a fixed arrangement of related values. As you process these collections, distinguish an operation that computes a result from an operation that changes the original data. Gradebook calculations are easier to verify when the original order stays available.

## Learning objectives

- Index and slice a sequence
- Distinguish list mutation from creating a copy
- Filter values while preserving input order
- Compute a median for odd and even sizes
- Choose an explicit result for missing observations

## Ordered observations

Python lists keep their elements in insertion order. The position can carry meaning independently of the value, as when the first score belongs to the first attendance record.

```python
scores = [7, 5, 9]
print(scores[1], scores[-1])
print(scores[:2])
```

Index one retrieves the second score. Slicing returns another list. A slice can be empty even when the original contains several observations.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Mutation and aliasing

Assignment of a list to another name creates a second way to reach the same list. To experiment independently, make a shallow copy. That copy has its own positions, which is sufficient for a flat collection of numbers.

```python
original = [3, 1]
copy = original[:]
copy.append(8)
print(original, copy)
```

Appending changes the copy. Assigning the result of append to a name would store None. Inspect the changed list rather than treating the method as a constructor.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Filtering by a rule

To keep qualifying values, create an empty result and append each value that passes a condition. A single forward scan automatically preserves order and repeated observations.

```python
kept = []
for score in [6, 2, 6, 4]:
    if score >= 4:
        kept.append(score)
print(kept)
```

The two sixes remain separate. Removing entries from the source while iterating can shift later elements and make the loop skip observations.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Find the centre

Sorting creates the numerical order needed for a median. When the length is odd there is one middle position. When it is even there are two central observations. Either way, reason in positions before looking up values.

```python
values = sorted([8, 2, 4, 6])
middle = len(values) // 2
print(values[middle - 1], values[middle])
```

The pair is four and six. The upper middle position is not by itself the median for an even count. Sorting removes the meaningful original order from the working copy.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Fixed groups

A tuple groups a fixed number of related values. Unpacking assigns descriptive names according to position. Use it when a row has a known shape and each position has a distinct role.

```python
row = ('Mira', 8)
name, points = row
print(f'{name}: {points}')
```

Unpacking requires the expected number of positions. Think about what each position represents before attempting to process a table of rows.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## From examples to exercises

### Copy a prefix

Return a list containing the first n elements in their original order. A nonnegative n can exceed the length. A slice already handles short input. An independent list lets a caller edit the prefix without changing the source positions.

A worked call to `prefix` supplies `[[2,4,6],2]` and should produce `[2,4]`. Compare it with `[[],3]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Keep passing scores

Return every score at least cutoff, preserving duplicates and input order. A repeated grade represents a different observation. Deduplication would change the meaning of a class record.

A worked call to `passing` supplies `[[4,7,4],4]` and should produce `[4,7,4]`. Compare it with `[[],0]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Adjacent changes

Return the differences between consecutive numbers, each later value minus its immediate predecessor. Fewer than two inputs yield an empty list. Start at the second element so every position you visit has a predecessor. Differences have a direction, so subtraction order matters.

A worked call to `changes` supplies `[[3,7,2]]` and should produce `[4,-5]`. Compare it with `[[8]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Ordered pairs

Each input row contains two numbers. Return a list of their sums in row order. An empty table returns an empty list. Unpack each two-position row into names. The number of outputs must equal the number of input rows.

A worked call to `pair_totals` supplies `[[[1,2],[5,4]]]` and should produce `[3,9]`. Compare it with `[[]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Gradebook statistics

The department needs a small statistical report for a class. Preserve every student's original score and compute three separate measures. An empty class is a legitimate input during enrollment. Return JSON-friendly values so that a course page can display the result without parsing console text.

Return the arithmetic mean, or None for an empty list. Scores are finite numbers. Zero represents a measured score. An empty class has no measured score, so its result must be distinguishable from a zero average.

Return the central value after sorting or the mean of the two central values for even length. Return None for an empty list. Construct the ordered view without changing the attendance order. Decide which positions matter before retrieving the corresponding observations.

Return a rank for each original score. Rank equals one plus the number of scores strictly greater. Equal scores share the same rank. A tie occupies multiple positions in the class. Counting strictly greater observations preserves the resulting gaps between rank numbers.

## Common mistakes

- Assigning the result of append back to the list replaces the name with None. Observe the modified list instead.
- Sorting the attendance list in place destroys the association between original positions and students.
- Computing a mean for an empty collection divides by zero. Agree on a distinct missing result before reducing values.
- Returning just the upper central observation for an even-sized group shifts the median upward.
- Counting scores greater than or equal to a student's score makes tied students outrank themselves.

## Reading a grade distribution

Consider two classes with scores [0, 5, 10] and [5, 5, 5]. Both have the same mean and median. Only the first contains a student who earned no points. A gradebook should preserve the original records even after it publishes aggregate measures. To explain a result, record the number of observations, describe the calculation and identify which kinds of variation that calculation discards.

## Summary

A sequence carries both values and order. Preserve the source sequence when a later report still depends on its positions. A sorted copy is useful for the median, while ranking needs an answer aligned with the original input. Empty and one-element collections deserve explicit attention because operations involving neighbors or central positions depend on length. Choose an output shape that a caller can interpret directly. A list of ranks aligns with students, while a single numeric statistic describes the class as a whole.

## Self-check questions

1. Why can two names refer to the same list?
2. How does a slice differ from indexing?
3. Which median positions are needed for four observations?
4. Why should filtering preserve duplicate scores?
5. How can the result distinguish an empty class from a class averaging zero?

