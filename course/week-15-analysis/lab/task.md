# Final project: field station analysis

A regional monitoring team needs an auditable report from a list of [site, reading] rows. A usable site is a nonblank string after trimming its outer whitespace. Readings may be numbers, numeric strings, nulls or invalid strings. Retain only finite numeric readings, including negative values and zero. Build the cleaned table, calculate a site summary, then create a headless bar chart and return the information displayed by its axes. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Clean observations

`clean(rows)`

Return [trimmed site, float value] rows for all usable observations in encounter order. Treat a blank or non-string site as invalid. Inputs contain no booleans.

Site cleaning and numeric cleaning are independent checks. A valid reading cannot rescue a missing station identifier.

Input `[[[" A ","2"],["B","bad"]]]` → return `[["A",2]]`  
Input `[[]]` → return `[]`

## 2. Site summary

`summary(rows)`

Return a mapping from site to an object with count and mean fields for its clean observations. Report the numeric mean without rounding.

Count accepted observations as well as computing the mean. Otherwise readers cannot distinguish a single observation from a well-sampled site.

Input `[[["A",2],["A",4]]]` → return `{"A":{"count":2,"mean":3}}`  
Input `[[]]` → return `{}`

## 3. Chart data

`chart(rows)`

Use Matplotlib Agg to create one bar per clean site, ordered by site name, with height equal to its mean. Return an object containing labels and heights lists extracted from the plotted axes. Close the figure.

The grader can inspect chart semantics without requiring a graphical display. Label order and height order must come from the same site ordering.

Input `[[["B",8],["A",2]]]` → return `{"labels":["A","B"],"heights":[2,8]}`  
Input `[[]]` → return `{"labels":[],"heights":[]}`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
