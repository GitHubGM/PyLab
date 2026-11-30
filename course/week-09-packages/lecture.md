# Modules, packages and isolated environments

A report works on one student's computer and fails on another because the computers resolve the same import differently. A module provides names, a package organizes related modules, and an installed distribution supplies files to an environment. Those ideas are related but distinct. In KodDapter each assignment retains its own installed packages. Installing a library for a practice exercise does not make it available in the lab. The Libraries panel records exact versions and the grader uses the environment saved with the submission.

## Learning objectives

- Describe how an import makes a module available
- Separate a distribution name from an import name
- Select and export a pinned requirement
- Construct deterministic text with a Rich console
- Separate report data from terminal presentation

## Import a module

The standard library ships with Python. Import a module to access its names through a namespace. Keeping the module in the expression makes the origin of a helper clear, especially when several packages provide similarly named operations.

```python
import math
print(math.ceil(2.2), math.floor(2.2))
```

Ceiling and floor produce different neighbors for a noninteger. Installing a third-party distribution is unnecessary for a standard-library import.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Import a selected name

A from import brings a particular name into the current module. This can improve readability for a widely recognized helper. Avoid importing every name, which makes it difficult to discover where a binding originated.

```python
from statistics import mean
observations = [3, 5, 7]
print(mean(observations))
```

The calculation receives a sequence. Assigning a new value to the name mean later would hide the imported helper in this module.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Inspect an installed distribution

The importlib metadata API reports installation metadata for a distribution. This is useful when a feature behaves differently across machines. Install rich in the practice environment before running the next example.

```python
from importlib.metadata import version
print(version('rich'))
```

The printed release identifies the installed distribution. A successful import in an unrelated workspace says nothing about which version is installed here.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Capture terminal output

A Rich Console can write to a text stream instead of the actual terminal. Fix its width and disable terminal colors for reproducible plain text. This makes presentation code testable through ordinary string comparisons.

```python
from io import StringIO
from rich.console import Console
stream = StringIO()
console = Console(file=stream, width=40, color_system=None)
console.print('Station ready', markup=False)
print(stream.getvalue().strip())
```

The stream owns the captured characters. Markup can reinterpret square brackets, so disable it for literal data supplied by another person.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Import an organized component

A Rich Text object represents text and optional styles independently of the final device. Its plain property gives the original characters. Use this to test the information in a report before considering presentation choices.

```python
from rich.text import Text
label = Text('Sampling', style='bold')
label.append(' complete')
print(label.plain)
```

The style does not add visible markup to the plain property. Manually inserting terminal escape characters into data makes comparisons and exports harder.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## From examples to exercises

### Round a requirement

Use ceiling division to return the number of boxes required for nonnegative items and positive capacity. A partially filled box counts as one. A standard-library arithmetic helper can express the rounding rule. Decide whether a zero-size shipment consumes a box.

A worked call to `whole_boxes` supplies `[9,4]` and should produce `3`. Compare it with `[0,4]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Describe a pin

Return a requirements line with the given distribution name, two equals signs and the exact supplied version. Inputs are already valid. Preserve version components as text. Numeric conversion could remove a significant trailing component.

A worked call to `requirement` supplies `["rich","13.9.4"]` and should produce `"rich==13.9.4"`. Compare it with `["x","1.0"]`, for which the contract gives `"x==1.0"`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Build a manifest

Return sorted exact requirement lines joined by newline without a trailing newline. An empty mapping gives the empty string. A deterministic manifest makes two exports easy to compare. Sort by package name before formatting each line.

A worked call to `manifest` supplies `[{"b":"2.0","a":"1.0"}]` and should produce `"a==1.0\nb==2.0"`. Compare it with `[{}]`, for which the contract gives `""`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Join styled labels

Use rich.text.Text to assemble the parts separated by one space and return the resulting plain text. Preserve characters such as square brackets. Install the course pin before running the exercise. A plain-text interface permits tests to check content without terminal emulation.

A worked call to `rich_label` supplies `[["North","lab"]]` and should produce `"North lab"`. Compare it with `[[]]`, for which the contract gives `""`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Formatted stock report using Rich

A technician prints a compact stock report for a narrow terminal and archives the same report as plain text. Build the data in sorted product order, format quantities and render using a Rich Console directed to a string buffer. The archived report must preserve literal brackets in product names. Inputs are short enough to fit a width of eighty columns.

Return a sorted list of [product, quantity] pairs, ordered by product name. Preserve zero quantities. Ordering is a data decision shared by the printed and archived versions. A zero balance is useful information to the technician.

Return the literal product name, a space, a vertical bar, another space and the integer quantity. Use a consistent separator. The returned line serves both the screen renderer and a plain-text archive.

Return a Rich-rendered string beginning with STOCK and a newline, then one formatted row and newline per product. Disable color, markup, emoji and highlighting. Width is 80. A newline belongs to the archived format. If a printed report looks right but a comparison fails, inspect its representation to reveal spaces and line endings.

## Common mistakes

- Installing a distribution in another work's environment leaves the current work unchanged. Check the environment associated with the submission.
- A similarly named workspace file can shadow an import. Choose filenames that do not collide with libraries you need.
- Parsing version components as floats changes release identifiers. Preserve the supplied version spelling.
- Leaving markup enabled can turn a bracketed product name into formatting instructions.
- Comparing terminal escape sequences couples a test to a display device. Capture the agreed plain report at a fixed width.

## Reproducing an environment

Export the requirements before changing a version. Record the workspace name beside the export so a colleague can associate the package list with the report that produced it.

## Summary

Imports connect a program to a module, while installation places a distribution and its dependencies in an environment. Pinning a release and recording the resolved dependency versions helps reproduce a report later. Separate report rows, line formatting and rendering so a difference can be traced to a specific stage. Rich can render styled objects to a console or capture a plain report in a text stream. A reproducible report fixes the ordering, terminal width and treatment of literal user text before comparing the resulting characters.

## Self-check questions

1. How does a module differ from an installed distribution?
2. Why pin a library version for grading?
3. When is a standard-library import sufficient?
4. Which console settings prevent data from being interpreted as formatting?
5. How would you reproduce a report in a fresh workspace?

