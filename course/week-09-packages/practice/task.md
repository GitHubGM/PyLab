# Modules, packages and isolated environments practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Round a requirement

`whole_boxes(items, capacity)`

Use ceiling division to return the number of boxes required for nonnegative items and positive capacity. A partially filled box counts as one.

A standard-library arithmetic helper can express the rounding rule. Decide whether a zero-size shipment consumes a box.

Input `[9,4]` → return `3`  
Input `[0,4]` → return `0`

## 2. Describe a pin

`requirement(name, version)`

Return a requirements line with the given distribution name, two equals signs and the exact supplied version. Inputs are already valid.

Preserve version components as text. Numeric conversion could remove a significant trailing component.

Input `["rich","13.9.4"]` → return `"rich==13.9.4"`  
Input `["x","1.0"]` → return `"x==1.0"`

## 3. Build a manifest

`manifest(pins)`

Return sorted exact requirement lines joined by newline without a trailing newline. An empty mapping gives the empty string.

A deterministic manifest makes two exports easy to compare. Sort by package name before formatting each line.

Input `[{"b":"2.0","a":"1.0"}]` → return `"a==1.0\nb==2.0"`  
Input `[{}]` → return `""`

## 4. Join styled labels

`rich_label(parts)`

Use rich.text.Text to assemble the parts separated by one space and return the resulting plain text. Preserve characters such as square brackets.

Install the course pin before running the exercise. A plain-text interface permits tests to check content without terminal emulation.

Input `[["North","lab"]]` → return `"North lab"`  
Input `[[]]` → return `""`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
