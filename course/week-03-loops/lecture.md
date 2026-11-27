# Loops and accumulated results

A game designer wants to replay a sequence of guesses and explain the final score. Writing a separate branch for every possible round would bind the program to a particular game length. Repetition lets one instruction describe many rounds. The challenge is deciding what to remember after each round and when to stop. A useful trace records both the next item and the current state. By the end of the week you will be able to predict the result of an empty loop, select boundaries for repeated work and justify a stopping condition.

## Learning objectives

- Trace a counted loop with range
- Choose an initial value for an accumulator
- Separate a running count from a running total
- Stop iteration at the first decisive event
- Explain why a while loop will terminate

## A sequence of turns

The range function describes a sequence of integers. Its upper boundary is excluded. That convention makes the length of a range starting at zero equal to the upper bound. A for loop supplies each integer to its body in turn.

```python
for turn in range(3):
    print(turn)
```

The displayed values are zero, one and two. The final boundary marks where iteration stops. When a player-facing counter starts at one, choose the boundaries deliberately instead of printing the internal index.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Accumulate a total

An accumulator carries a partial answer between iterations. Give it a value that already represents the answer for no items. Update it using the current item. After each update, it should describe everything processed so far.

```python
total = 0
for n in range(1, 5):
    total += n
    print(n, total)
```

The last line of output pairs four with ten. Resetting total inside the loop loses earlier contributions. Check that the meaning of the variable stays the same after every iteration.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Count selected events

A counter may change less often than a loop variable. Put its update inside the condition that defines the event. Remainder arithmetic is useful for periodic events, such as a bonus awarded on every third turn.

```python
bonuses = 0
for turn in range(1, 8):
    if turn % 3 == 0:
        bonuses += 1
print(bonuses)
```

Two turns receive bonuses. The final count is independent of the numbers printed on those turns. Adding turn rather than one would accumulate turn numbers instead of counting events.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Wait for a state change

Use while when the stopping condition describes a state rather than a preselected number of items. Work through at least two iterations on paper. Identify which update moves the state toward the point where the test will become false.

```python
energy = 7
while energy > 0:
    print(energy)
    energy -= 3
```

The final subtraction can cross zero without landing on it. A test for exact equality could miss the stopping point. A loop with no state change can use its whole time allowance without making progress.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Stop after the first match

Some games end immediately when the target is reached. A break exits the current loop and skips the remaining turns. A running count should reflect only events that actually occurred before the game stopped.

```python
target = 4
attempts = 0
for guess in range(1, 9):
    attempts += 1
    if guess == target:
        break
print(attempts)
```

Four attempts were made, including the successful one. Moving the increment below the break changes that convention. Explicitly describe whether the decisive event counts toward the total.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## From examples to exercises

### Inclusive total

Return the sum of the integers from 1 through n. For nonnegative n equal to zero the sum is zero. After processing a value the accumulator should equal the total up to that value. The empty sum gives the correct initial state.

A worked call to `sum_to` supplies `[4]` and should produce `10`. Compare it with `[0]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Count even turns

Return how many even positive integers occur from 1 through n inclusive. The input is a nonnegative integer. Keep zero out of the candidate turns. It is even, but it falls outside the interval specified by the game.

A worked call to `even_count` supplies `[5]` and should produce `2`. Compare it with `[0]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Multiply rewards

Return the product of integers from 1 to n inclusive. An empty product is one, and n is nonnegative. A product needs a different starting value from a sum. Starting at zero would erase every later factor.

A worked call to `reward` supplies `[4]` and should produce `24`. Compare it with `[0]`, for which the contract gives `1`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Reach a threshold

Return how many whole days are needed to reach at least target points, starting at zero and earning a positive daily amount. Target is nonnegative. Reaching a threshold and crossing it both end the count. Identify one case that lands exactly on the target and one that overshoots.

A worked call to `days` supplies `[10,3]` and should produce `4`. Compare it with `[0,2]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Number game replay

A classroom guessing game stores rounds as a string of decimal digits. Each digit represents one guess at a secret integer between zero and nine. Replay the supplied rounds in order, stop on the first correct guess, and produce a compact numerical summary. The empty string represents a game that has not started.

Return the number of guesses consumed, counting the first matching guess. Consume the entire string if the secret is absent. Iterating directly over text supplies one character per turn. Convert each character before comparing it to the numeric secret.

Return the smallest absolute difference between any guess and the secret. Return -1 when no guess was made. An absent observation has a distinct result. Starting the minimum at zero would incorrectly imply a perfect guess in every game.

A win on turn k earns the larger of zero and 11 minus k. Return zero if the game ends without a correct guess. The first matching guess wins. Later duplicates must not add further points, and a long game must never earn negative points.

## Common mistakes

- Starting a product at zero ensures that every later result stays zero. Use the empty product as the starting state.
- Resetting a total inside the body forgets all earlier iterations.
- A range ending at the last required turn leaves that turn out. Compare the generated turn numbers with the game specification.
- Waiting for a decreasing counter to equal zero can miss termination if an update crosses below zero.
- A break placed before counting the winning guess makes a first-turn win appear to take no turns.

## Summary

Loops separate a repeated action from the policy that controls repetition. Define the meaning of the state before writing the body. A sum describes a partial total, a counter describes a number of events, and a minimum describes the best observation so far. Each needs a justified initial value and an update that preserves its meaning. In a game trace, state precisely whether the current turn has been counted at the point you check for a win. Then test the empty replay and a replay that succeeds immediately.

## Self-check questions

1. What answer belongs to an empty sum?
2. Why is the upper boundary of range easy to misread?
3. Where must a turn counter change to include a winning guess?
4. Which part of a while loop establishes progress?
5. What happens when a running minimum starts at zero for nonnegative distances?
