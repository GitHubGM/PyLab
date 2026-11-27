# Testing, debugging and mutation analysis

A developer fixes a billing defect and runs a test suite. Every test passes, but the defect returns a month later. Green output is evidence only for the cases actually exercised. In this lesson you will distinguish three activities: stating what correct behavior looks like, finding a minimal input that reproduces a defect, and checking whether a suite detects a plausible incorrect implementation. The last activity is mutation testing. A small deliberately faulty alternative is called a mutant. A suite kills a mutant when it passes on the correct behavior and fails on the alternative.

## Learning objectives

- Write assertions with independently derived expected values
- Parametrize a pytest check with meaningful cases
- Reduce a failure to a decisive boundary input
- Explain the difference between an incorrect result and an exception
- Evaluate test strength by distinguishing several faulty implementations

## An executable claim

An assertion says that a condition should hold at this point. It is most informative when the value being tested and the expected value are easy to inspect independently. Start with a tiny function and one case whose answer can be derived on paper.

```python
def total(count, unit):
    return count * unit
assert total(3, 4) == 12
print('verified')
```

The print is reached only if the assertion holds. Computing the expected result with the function under test would produce a circular check.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Parametrize a check

A parametrized pytest function describes one assertion that can run with several argument sets. Each row should have a reason for being present. In an offline exercise the same rows can also be replayed directly to illustrate the assertion without invoking test discovery.

```python
rows = [(0, 0), (2, 4), (-2, 4)]

def pytest_generate_tests(metafunc):
    metafunc.parametrize('value, expected', rows)

def test_square(value, expected):
    assert value * value == expected
for value, expected in rows:
    test_square(value, expected)
print(len(rows))
```

When pytest collects this module, the pytest_generate_tests hook supplies each pair as a separate case. Running the file directly exercises the same assertions with an ordinary loop. The negative input distinguishes squaring from an implementation that simply doubles the input. Many positive examples can still miss that difference.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Find the first disagreement

Compare a simple baseline with a suspected implementation over a small domain. Stop at the first disagreement and inspect the values at that input. A short reproducer is easier to explain than a long trace with many unrelated observations.

```python
def reference(n):
    return n >= 3
def candidate(n):
    return n > 3
for n in range(6):
    if reference(n) != candidate(n):
        print(n)
        break
```

Only the boundary distinguishes these comparisons. Measuring the number of cases alone cannot tell you whether a suite includes the important one.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Read exception information

A failure to return a value is different from returning the wrong value. Catch a specific expected exception when testing documented error behavior. Record the class of the exception so the caller knows what recovery is possible.

```python
try:
    int('bad')
except ValueError as error:
    print(type(error).__name__)
```

The failing conversion is intentional. Catching every exception without checking its type would allow an unrelated defect to masquerade as the expected error.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Replay a mutation

To evaluate a test set, run the same asserted cases against more than one behavior. A correct baseline must pass first. Only then is a failure on an alternative evidence of useful discrimination.

```python
cases = [(0, 0), (1, 1), (3, 9)]
for name, fn in [('square', lambda x: x*x), ('double', lambda x: x+x)]:
    print(name, all(fn(x) == y for x, y in cases))
```

The result should accept square and reject double. A suite with incorrect expected values might reject both, which does not demonstrate that it recognizes the required behavior.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## From examples to exercises

### Repair a clamp

Return value unchanged when nonnegative and zero otherwise. Use a test on each side of zero to guide the repair. A boundary case clarifies the rule but might pass on several faulty implementations. Combine it with cases that must increase and preserve the input.

A worked call to `nonnegative` supplies `[-3]` and should produce `0`. Compare it with `[0]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Test an interval

Return True exactly when lo is less than or equal to value and value is strictly less than hi. Endpoints can coincide. The two boundaries have different inclusion rules. A test in the middle cannot reveal which endpoints the code accepts.

A worked call to `inside` supplies `[2,2,4]` and should produce `true`. Compare it with `[4,2,4]`, for which the contract gives `false`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Locate a mismatch

Return the first index at which lists disagree. If one is a proper prefix of the other, return the shorter length. Return None for equal lists. Checking paired positions alone overlooks unequal lengths. Decide what evidence demonstrates that the complete results match.

A worked call to `first_difference` supplies `[[1,3],[1,2]]` and should produce `1`. Compare it with `[[],[]]`, for which the contract gives `null`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Summarize failed cases

Each row is [name, actual, expected]. Return names of failed comparisons in order using ordinary Python equality. Duplicate names remain separate. Retaining names gives a developer a starting point for investigation. A count alone cannot identify which behavior needs attention.

A worked call to `failures` supplies `[[["a",1,1],["b",2,4]]]` and should produce `["b"]`. Compare it with `[[]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Test and repair the billing module

A billing service has shipped an incorrect tier rule. Repair billing.py, connect the charge adapter, and design a small parametrized pytest suite. Within the permitted domain of zero through fifty whole units, zero costs nothing. Every nonempty order costs a setup fee of five plus two per unit for the first ten units and one per additional unit. The tests you design are graded separately from the repaired calculation.

Return the cost for an integer from zero through fifty inclusive. Delegate this interface to the repaired invoice function in billing.py. Separate the defect repair from the tests that expose it. An incorrect implementation can agree with the contract over an entire tier.

Return between one and sixty [units, expected] pairs for your pytest test. Every pair must be correct. Earn coverage credit when this same suite rejects faulty fee or tier behavior. Use only the published integer domain. The same submitted vectors drive pytest and independent grader comparisons. Choosing only examples below the price transition cannot expose every plausible defect.

## Worked investigation

Debugging a tiered tariff often becomes simpler when you compare adjacent bills. At zero units there is no setup charge. Moving from zero to one therefore changes the bill by more than the cost of one unit. Within a tier, adjacent bills differ by a constant amount. At a tier transition that difference changes again. These observations give you a way to select tests without knowing the source code of a faulty alternative. Draw a small table of quantities and totals, mark the rows at which the pattern changes, and select assertions that demonstrate each change. Finally calculate the expected totals by hand to keep them independent of the implementation.

## Common mistakes

- Computing an expectation by calling the implementation under test allows a defect to confirm itself.
- A suite that rejects the correct implementation cannot earn credit for detecting faulty behavior.
- Testing only ordinary positive quantities misses the special policy for an empty order.
- A syntax or import failure prevents tests from running. It provides different evidence from a failed assertion about a returned price.
- A passing suite on every mutant may contain many assertions that all exercise the same uninformative region.

## Summary

Testing combines examples with a reason to trust their expected outcomes. A useful debugging sequence isolates one disagreement, explains the rule that applies and reruns the smallest decisive check. Parametrized pytest cases express related assertions without duplicating the test body. Mutation analysis then examines the suite itself. A valid suite accepts the baseline and rejects plausible faulty choices through assertion failures. For a tiered bill, include examples that expose the setup fee, the empty order and the change in marginal price near the tier boundary.

## Self-check questions

1. What makes an expected value independent?
2. Why can one boundary example catch a defect missed by many ordinary examples?
3. What must happen on the correct implementation before a mutant failure is meaningful?
4. Which observation distinguishes an unexpected exception from a wrong value?
5. How could a suite pass on both correct and incorrect behavior?

