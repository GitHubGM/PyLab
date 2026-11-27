# Data analysis with NumPy, pandas and Matplotlib

A research team collects readings from several field stations. Some values arrive as strings, some rows are incomplete and a site with many observations should not automatically dominate every comparison. A reproducible analysis states which rows are eligible, how numeric text is interpreted, which quantity is aggregated and how a visual display relates to the reported numbers. This final week connects NumPy arrays, pandas data frames and Matplotlib figures. The grader inspects structured results and chart data, giving you a way to test numerical decisions independently of a particular display or image size.

## Learning objectives

- Convert observations to numeric values with an explicit missing-data policy
- Apply array operations and masks
- Group a data frame and export ordinary Python values
- Construct a figure with the noninteractive Agg backend
- Relate chart labels and heights to the reported aggregation

## Arrays carry numeric types

An array provides elementwise arithmetic and a consistent numeric representation. A Python list multiplied by two repeats its entries. A numeric NumPy array multiplied by two doubles each entry. Choose the representation that matches the intended operation.

```python
import numpy as np
values = np.array([2, 4, 7], dtype=float)
print((values * 2).tolist())
```

Converting back to a list makes the result straightforward to serialize. Do not rely on every NumPy scalar having a built-in JSON representation.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Mask before reducing

A boolean mask identifies which observations satisfy a condition. Apply the mask before calculating an aggregate. Decide separately what the result should be if the mask selects nothing.

```python
import numpy as np
values = np.array([3, -1, 0, 5])
selected = values[values >= 0]
print(selected.tolist(), float(selected.mean()))
```

A valid zero contributes to the denominator of the mean. Removing zero together with missing values changes the statistic even if the numerator stays the same.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Coerce numeric text

A data frame gives names to columns and retains rows while you transform them. Converting a column with errors set to coerce marks invalid numeric spellings as missing. Drop missing observations only after deciding which columns a calculation requires.

```python
import pandas as pd
frame = pd.DataFrame({'site':['A','B','A'], 'raw':['3','bad','0']})
frame['value'] = pd.to_numeric(frame['raw'], errors='coerce')
print(frame.dropna(subset=['value'])['value'].tolist())
```

The two valid rows survive in encounter order. Dropping rows based on every optional column can discard valid measurements for unrelated reasons.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Group at the intended level

A group operation divides observations by a key and computes a value for each group. A mean within each site answers a different question from a mean across all readings. Keep counts available when comparing groups of different sizes.

```python
import pandas as pd
frame = pd.DataFrame({'site':['B','A','B'], 'reading':[2,5,8]})
print(frame.groupby('site')['reading'].mean().to_dict())
```

The result associates each mean with its site. Sorting the values alone before attaching labels could pair a site with the wrong aggregate.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Plot without a window

A noninteractive backend allows figure creation in a worker without a desktop. Use an explicit figure and axes. The bar objects retain their numeric heights so that a test can inspect the generated display without comparing pixels.

```python
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
bars = ax.bar(['North','West'], [4,7])
print([float(b.get_height()) for b in bars])
plt.close(fig)
```

Closing the figure releases resources after the report is built. Calling show is unnecessary for a pipeline that produces chart data or writes an image.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## From examples to exercises

### Scale readings

Use NumPy to multiply every numeric value by factor. Return a JSON-friendly list in input order. Keep the scale factor outside the array constructor. The output has the same number of observations as the input.

A worked call to `scale` supplies `[[2,-1],3]` and should produce `[6,-3]`. Compare it with `[[],0]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Clean a column

Convert numeric strings and numbers to floats. Skip missing, unparseable and nonfinite values. Retain order and zero. Inputs contain no booleans. A successfully parsed infinity is still outside the finite measurement domain. Combine conversion with an explicit finiteness rule.

A worked call to `numeric` supplies `[["2","bad",0]]` and should produce `[2,0]`. Compare it with `[[]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Group totals

Given valid [site, numeric reading] rows, return the sum for each site as a JSON-friendly dictionary. Preserve sites whose sum is zero. After grouping, the site becomes the index of the resulting series. Export both index labels and aggregate values.

A worked call to `totals` supplies `[[["A",2],["A",1]]]` and should produce `{"A":3}`. Compare it with `[[]]`, for which the contract gives `{}`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Describe a distribution

Return [minimum, median, maximum] for a nonempty list of finite numbers, using the arithmetic midpoint for an even-length median. Return an empty list if there are no observations. Each returned position has a defined meaning. An empty dataset has no minimum or maximum, so treat that case before reducing the array.

A worked call to `spread` supplies `[[5,1,3]]` and should produce `[1,3,5]`. Compare it with `[[]]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Final project: field station analysis

A regional monitoring team needs an auditable report from a list of [site, reading] rows. A usable site is a nonblank string after trimming its outer whitespace. Readings may be numbers, numeric strings, nulls or invalid strings. Retain only finite numeric readings, including negative values and zero. Build the cleaned table, calculate a site summary, then create a headless bar chart and return the information displayed by its axes.

Return [trimmed site, float value] rows for all usable observations in encounter order. Treat a blank or non-string site as invalid. Inputs contain no booleans. Site cleaning and numeric cleaning are independent checks. A valid reading cannot rescue a missing station identifier.

Return a mapping from site to an object with count and mean fields for its clean observations. Report the numeric mean without rounding. Count accepted observations as well as computing the mean. Otherwise readers cannot distinguish a single observation from a well-sampled site.

Use Matplotlib Agg to create one bar per clean site, ordered by site name, with height equal to its mean. Return an object containing labels and heights lists extracted from the plotted axes. Close the figure. The grader can inspect chart semantics without requiring a graphical display. Label order and height order must come from the same site ordering.

## Worked investigation

Consider two station summaries. One station has ten readings clustered near two, while a second station has only one reading near twenty. A mean of the two station means gives both stations the same influence. A mean of all eleven readings gives each reading the same influence. Either calculation can be correct when its intended interpretation is stated. For this project the bars represent site means; each bar stands on its own. Include the count in the returned report so a reader can see the difference in sample sizes. Changing the chart order must move the labels and values together.

## Common mistakes

- Treating every false value as missing removes valid zeros and changes the mean.
- Coercing numeric text does not remove infinity. Check finiteness separately from parsing success.
- Grouping before trimming site identifiers splits observations for the same physical station.
- Sorting chart heights independently from labels silently assigns measurements to the wrong sites.
- Leaving figures open across repeated reports retains graphical resources even when no window is displayed.

## Summary

A data-analysis result depends on a sequence of explicit choices about validity, grouping and presentation. Clean the station identifier and measurement separately. Keep the accepted rows in input order for an audit, then group them to calculate counts and means. Export ordinary Python values at the JSON boundary. Finally construct the figure on a headless backend and inspect the semantic output, including the labels and heights actually assigned to bars. A test of chart data can catch a mislabeled comparison even when the resulting picture looks plausible.

## Self-check questions

1. Why can multiplying a list and multiplying a numeric array produce different results?
2. Why is a valid zero different from a missing observation?
3. What does a per-site mean weight equally?
4. Which data should a test read from a bar chart?
5. Why close figures in a repeated analysis pipeline?
