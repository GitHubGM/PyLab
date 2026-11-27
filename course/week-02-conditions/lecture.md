# Conditions and boolean logic

A fare inspector needs the same answer from two clerks who process the same passenger. A table of rules seems sufficient until a passenger satisfies two rules at once. Decisions require both a test and an agreement about priority. Python evaluates a condition when execution reaches it, follows the selected block, and continues below the decision. This week you will turn short written policies into reproducible decisions, including exact thresholds, ties and exceptional cases. Start with a few passengers you can price mentally. Use them to check the translation before trying a longer policy.

## Learning objectives

- Express inclusive and exclusive thresholds
- Distinguish assignment from comparison
- Predict which branch wins when conditions overlap
- Use boolean combinations to represent eligibility
- Check a policy at its exact boundary

## A comparison produces a value

A temperature warning is itself a piece of data. You can compute the warning without immediately acting on it. Comparisons produce True or False. These values can be printed and inspected before you introduce a branch.

```python
temperature = 30
warn = temperature >= 30
print(warn)
```

At thirty degrees the equality part of the comparison matters. Try 29.9 and then 30.1. A strict greater-than comparison would put the boundary reading in the other category.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Select one alternative

Indentation groups the statements that belong to a condition. An else clause handles the complementary case without restating the condition. This reduces the risk that two handwritten tests leave an input unclassified.

```python
balance = 8
cost = 8
if balance >= cost:
    print('approved')
else:
    print('declined')
```

Exactly enough credit should allow a purchase. Each branch can contain several statements at the same indentation level. A line moved outside that block runs for both outcomes.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Order overlapping rules

Use elif when alternatives should be considered in order and exactly one of them should win. Later conditions are evaluated only if all earlier conditions failed. Place a narrower condition ahead of a wider condition that includes it.

```python
score = 92
if score >= 90:
    print('distinction')
elif score >= 60:
    print('pass')
else:
    print('review')
```

Ninety-two satisfies two of the numerical tests. The first branch gives the intended label. A broad passing threshold placed first would silently hide the distinction branch.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Combine independent requirements

A room reservation might require both a permitted day and enough free seats. Give each requirement a short meaningful name before combining them. This makes the policy readable and gives you individual values to examine when investigating a refusal.

```python
weekday = True
seats = 4
group = 4
fits = group <= seats
print(weekday and fits)
```

With and, a single failed requirement rules out the booking. With or, either requirement would suffice. Switching between these operators changes the policy even though the program still runs.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Guard a calculation

A condition can protect an operation that needs a nonzero divisor. Arrange the dangerous calculation inside the branch where its precondition is known. A guard is particularly helpful when zero has a reasonable meaning in the problem.

```python
distance = 15
hours = 0
if hours > 0:
    print(distance / hours)
else:
    print('duration required')
```

Python never evaluates the division in the second branch. Moving the division above the test loses the protection. A message about a missing duration should not be mistaken for a valid speed.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## From examples to exercises

### Freezing alert

Return a boolean indicating whether the reading is at or below freezing, defined as zero degrees Celsius. An inclusive boundary makes zero a particularly informative test. Use a comparison directly to keep the result boolean.

A worked call to `freezing` supplies `[4]` and should produce `false`. Compare it with `[0]`, for which the contract gives `true`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Gate admission

Return whether a visitor may enter. Visitors aged sixteen or more enter independently. Younger visitors require an accompanying adult. Separate the independent age rule from the accompanying-adult rule before joining them. Either one suffices for admission.

A worked call to `admit` supplies `[12,true]` and should produce `true`. Compare it with `[16,false]`, for which the contract gives `true`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Three-way label

Return negative, zero or positive as a lowercase string according to the sign of the input. An explicit equality case prevents zero from inheriting a label intended for strictly positive readings.

A worked call to `sign_label` supplies `[-2]` and should produce `"negative"`. Compare it with `[0]`, for which the contract gives `"zero"`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Booking price

Return the integer ticket price. Children under twelve pay 3 every day. All other visitors pay 9 on weekends and 7 on weekdays. The child rule takes precedence. Test one passenger to whom both the child and weekend descriptions apply.

A worked call to `booking` supplies `[7,true]` and should produce `3`. Compare it with `[12,false]`, for which the contract gives `7`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Community electricity tariff

A housing cooperative bills each meter in whole energy units. Translate the tiered usage rule and a fixed service fee into a monthly price. The fee waiver is a separate policy decision. The accountant also needs a category name to print on a statement, including for meters with zero usage.

For nonnegative units charge 2 per unit through 10 inclusive and 3 per additional unit. Return the numeric usage charge. Only the excess consumption gets the higher price. Repricing every unit when a meter crosses ten would create an abrupt jump in the bill.

Return usage charge plus a service fee of 5 unless waived is true. A zero-usage meter still owes the service fee when it is due. Compute the consumption charge independently of the fee rule. This separation makes it possible to explain every part of the final price.

Return idle for zero units, standard for 1 through 10, and high for any larger nonnegative whole number. The category describes usage, so changing a waiver must not change the category. Two adjacent meter readings test the main tier transition.

## Common mistakes

- A strict comparison can exclude the exact cutoff. Include both the cutoff and a neighboring value in your examples.
- A wide condition placed before a narrower one can make the narrow branch unreachable.
- Two separate if statements can both run. Use an exclusive chain when a single category must be returned.
- Combining all eligibility conditions with and can reject visitors who qualify through an alternative route.
- Multiplying every unit by the top tier price charges earlier units twice at the boundary. Isolate the excess units.

## Summary

A decision translates a policy into a partition of its possible inputs. Equality determines which side owns a boundary. Ordering determines which overlapping rule has priority. For a multi-tier bill, distinguish the classification of a meter from the calculation of its price. Draw a small decision table for zero consumption, the last unit of one tier and the first unit of the next. Add a waiver to each of those examples and check which parts of the outcome it can affect.

## Self-check questions

1. How does equality affect an inclusive cutoff?
2. Why can two separate if statements print two categories?
3. When is an else clause more reliable than writing a second condition?
4. Which inputs distinguish a flat high tariff from a marginal high tariff?
5. How would you show that a fee waiver leaves consumption unchanged?
