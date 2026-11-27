# Data analysis with NumPy, pandas and Matplotlib practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Scale readings

`scale(values, factor)`

Use NumPy to multiply every numeric value by factor. Return a JSON-friendly list in input order.

Keep the scale factor outside the array constructor. The output has the same number of observations as the input.

Input `[[2,-1],3]` → return `[6,-3]`  
Input `[[],0]` → return `[]`

## 2. Clean a column

`numeric(values)`

Convert numeric strings and numbers to floats. Skip missing, unparseable and nonfinite values. Retain order and zero. Inputs contain no booleans.

A successfully parsed infinity is still outside the finite measurement domain. Combine conversion with an explicit finiteness rule.

Input `[["2","bad",0]]` → return `[2,0]`  
Input `[[]]` → return `[]`

## 3. Group totals

`totals(rows)`

Given valid [site, numeric reading] rows, return the sum for each site as a JSON-friendly dictionary. Preserve sites whose sum is zero.

After grouping, the site becomes the index of the resulting series. Export both index labels and aggregate values.

Input `[[["A",2],["A",1]]]` → return `{"A":3}`  
Input `[[]]` → return `{}`

## 4. Describe a distribution

`spread(values)`

Return [minimum, median, maximum] for a nonempty list of finite numbers, using the arithmetic midpoint for an even-length median. Return an empty list if there are no observations.

Each returned position has a defined meaning. An empty dataset has no minimum or maximum, so treat that case before reducing the array.

Input `[[5,1,3]]` → return `[1,3,5]`  
Input `[[]]` → return `[]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
