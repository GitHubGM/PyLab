# Setup, variables and everyday calculations

A field technician records one temperature, one distance and one time on a paper form. Her colleague types the numbers into a computer, runs a calculation and labels the result. Both people need to agree on what each number means. Python can follow the arithmetic exactly and still produce a useless answer if the time was in minutes and the formula expects hours. In this lesson a small program is a written record of those agreements. You will use the browser editor as a Python 3 workspace, run independent examples and inspect a value before sending it to the next calculation.

## Learning objectives

- Trace a sequence of assignments from top to bottom
- Distinguish integers, floats and text in a calculation
- Read a line of input and convert its type deliberately
- Format a result while preserving the value used for arithmetic
- Translate a measurement rule into an expression with explicit units

## Your first execution

Open a practice workspace and locate main.py. Python reads the text in that file as a sequence of instructions. The Run button starts a fresh interpreter. A name that you assigned during the previous execution does not survive. The editor keeps your file, so saving source and retaining a running interpreter are different operations. Start with a value whose meaning is immediately recognizable.

```python
station = 'North gate'
print(station)
station = 'West gate'
print(station)
```

The first line binds a name to some text. The second print observes the new binding. Quotation marks delimit the text in the source and disappear from normal printed output. If you remove them, Python tries to look up a name.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Assignment takes a snapshot

Think of a name as a label that can be attached to a value. An assignment evaluates its right side immediately. When the expression refers to another number, Python uses the number available at that moment. It does not install a formula that recalculates automatically like a spreadsheet cell.

```python
tickets = 3
price = 4
total = tickets * price
price = 5
print(total, tickets * price)
```

The console contains 12 and 15. The stored total still describes the first purchase. To calculate a revised total you must execute the multiplication again. A common error is to update a price and expect every previous calculation to change.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Choose the operation

A bus covers several equal sections of road. To calculate the average speed, find the total distance before dividing by the duration. Parentheses make a calculation easier to review, even when the language would apply the same order without them. Division using a slash produces a floating-point result.

```python
section_km = 12
sections = 3
minutes = 45
hours = minutes / 60
print((section_km * sections) / hours)
```

The denominator is three quarters of an hour. Dividing a distance by a fraction of an hour increases its numerical value here. Write units beside each intermediate result on paper. Dividing by minutes while labelling the result kilometres per hour gives a plausible but incorrect number.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Text enters the program

The standard input box supplies text lines to the program. Type 4 in that box before trying the example. The input function removes the trailing line break. Even when a line looks entirely numeric, the returned value is text until a conversion such as int or float succeeds.

```python
line = input()
count = int(line)
print(line * 2)
print(count * 2)
```

The first multiplication repeats a string and the second doubles an integer. Both instructions are valid, which makes the type choice especially important. A decimal such as 4.5 cannot be converted by int directly from that spelling.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Presenting a measurement

The recipient of a report may need a fixed number of digits, while a later computation needs the original precision. An f-string lets you place an expression inside a piece of text. The format specification after the colon controls how that expression is displayed inside this particular string.

```python
metres = 1250
km = metres / 1000
print(f'Distance: {km:.1f} km')
print(km * 1000)
```

The final line uses the original floating-point value. Displaying fewer digits did not change the stored distance. Keep text labels out of numeric return values unless the assignment explicitly asks for formatted text.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## From examples to exercises

### Basket subtotal

Return the numeric cost of quantity identical units at price each. Prices and quantities are nonnegative. Do not add tax or round the result. Quantity is a count and price is a cost per unit. Their product has the units of money, which provides an independent check on your operation.

A worked call to `subtotal` supplies `[3,4]` and should produce `12`. Compare it with `[4.5,0]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Elapsed minutes

Convert nonnegative whole hours and extra minutes to one total number of minutes. Extra minutes may exceed 59. Compute the contribution of the hours before adding the minutes. An extra sixty minutes contributes exactly as much as one more hour.

A worked call to `elapsed` supplies `[1,15]` and should produce `75`. Compare it with `[0,0]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Share a bill

Return an equal numeric share of a nonnegative total. The number of people is a positive integer. Keep fractional amounts for the caller. Arithmetic division is the operation needed here. A whole-number quotient loses information when a bill cannot be split into equal integer amounts.

A worked call to `share` supplies `[15,2]` and should produce `7.5`. Compare it with `[0,3]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Format a reading

Return the sensor name, a space, an equals sign, a space, and the value with exactly two decimal places. Preserve the sensor name as supplied. The display contract includes spaces and trailing zeros. Use one format expression so the caller receives text that can be inserted directly into a report.

A worked call to `reading` supplies `["A",3]` and should produce `"A = 3.00"`. Compare it with `["East",0]`, for which the contract gives `"East = 0.00"`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Field station unit converter

A weather station sends distance, temperature and duration readings in different units. Produce three independent conversions that a field technician can call from a worksheet. The inputs already have the units named by the interfaces. All numeric inputs are finite. The technician needs full precision for the two numeric outputs and a fixed label for the human-readable receipt.

Return the number of kilometres in the given metres, using 1000 metres per kilometre. A signed input represents displacement. Changing the unit changes the size of the number. A one metre movement must be considerably less than one kilometre.

Return the Fahrenheit temperature using nine fifths of the Celsius value plus 32. The zero points of the scales differ. Apply the scale factor first and then add the offset. Freezing and boiling water give two familiar calibration readings.

Return a string with the duration in minutes to two decimal places, followed by one space and min. Input seconds are nonnegative. A label has a different purpose from the numeric conversions. Choose the return type according to the reader of the result.

## Common mistakes

- Treating input as already numeric can repeat its characters. Test the same spelling before and after conversion.
- Rebinding a price leaves an earlier subtotal at its previous value. Recompute any quantity that depends on the new price.
- Integer division discards a remainder. Use ordinary division when a fractional share is meaningful.
- A format such as .2f belongs inside a presentation step. Putting the resulting text back into arithmetic changes the operation.
- A unit conversion can run successfully in the wrong direction. Check it with a familiar pair such as one kilometre and one thousand metres.

## Summary

A Python script describes a sequence of observations and calculations. Names let later expressions use earlier results. The type of a value determines what an operation does, which is why a line of input usually needs conversion before arithmetic. Keep units visible in names, leave intermediate values numeric and format them when producing text for a reader. You can check a calculation independently by working through a small example, predicting the unit of the result and comparing the prediction with the console.

## Self-check questions

1. What will happen to an earlier total when a price variable is rebound?
2. How does the text returned by input differ from an integer?
3. Why does a duration in minutes need conversion in a kilometres-per-hour formula?
4. Which operation would you choose to retain a fractional share?
5. What changes when a format string specifies two decimal places?
