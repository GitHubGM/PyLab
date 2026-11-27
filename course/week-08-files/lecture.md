# Files, CSV, JSON and exceptions

A laboratory technician receives a new export after every measurement session. Sometimes a row is incomplete. Sometimes a comma appears inside a quoted note. A program that treats the file as a perfectly regular string will often work on the first sample and fail on the second. Reliable ingestion begins with an explicit agreement about the file format and about which defects to ignore. In the workspace, writable files live in the disposable working directory. Preserve durable work in the editor or return structured data to the caller.

## Learning objectives

- Read and close a text file with a context manager
- Parse quoted CSV fields using the standard library
- Convert JSON text into Python values
- Catch a specific expected parsing failure
- Separate malformed records from valid zero measurements

## File lifetime

Opening a file creates a resource that should be closed even if a calculation fails. A with statement associates the lifetime of the resource with an indented block. Specify an encoding so another computer interprets the bytes consistently.

```python
from pathlib import Path
path = Path('session.txt')
path.write_text('north\nsouth\n', encoding='utf8')
with path.open(encoding='utf8') as source:
    print(source.read().splitlines())
```

The result has two lines without their separators. Opening an existing file in write mode can erase earlier observations, so choose the mode before experimenting.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## Read CSV records

A comma inside a quoted field is part of the value. The csv module understands that convention. A file-like text stream lets an example exercise the same parser without depending on a particular file location.

```python
import csv, io
raw = 'station,note\nA,"wet, windy"\n'
for row in csv.DictReader(io.StringIO(raw)):
    print(row['note'])
```

The note remains one field. Splitting each line at every comma would produce a third field and shift later columns out of position.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## JSON has types

A JSON document represents values such as numbers, strings, arrays and objects. Decode it once and inspect the resulting Python structure. A string containing numeric characters is still a string after parsing.

```python
import json
entry = json.loads('{"count": 3, "unit": "mm"}')
print(entry['count'] + 2, entry['unit'])
```

The count can participate in arithmetic immediately because the JSON value was numeric. Do not evaluate incoming text as Python code.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Handle a narrow exception

A meter may use a dash for a missing reading. Convert each token inside a small try block and catch the particular error a bad conversion produces. Keep unrelated computations outside the handler so genuine defects are visible.

```python
values = []
for token in ['0', '-', '12']:
    try:
        value = int(token)
    except ValueError:
        continue
    values.append(value)
print(values)
```

The valid zero survives. Replacing every invalid token with zero would change the reported distribution and hide missing observations.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Keep parsing separate

A parsing helper can accept text and return a collection. The caller decides whether the source was a file, a form or a fixture. This separation makes small deterministic tests possible.

```python
import io
source = io.StringIO('INFO start\nWARN retry\n')
for line in source:
    level, message = line.rstrip('\n').split(' ', 1)
    print(level, message)
```

Limiting the split preserves spaces in a message. A parser must also describe what happens when the separator or the message is absent.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## From examples to exercises

### Read supplied text

Open the named UTF-8 workspace file using a context manager and return its lines without newline markers. Preserve interior blank lines. If the file is absent, return an empty list. Other errors should remain visible. The supplied files include morning.txt, empty.txt and single.txt. A trailing line terminator ends a line without creating a new record. Internal empty lines may carry information.

A worked call to `read_lines` supplies `["morning.txt"]` and should produce `["a","","b"]`. Compare it with `["empty.txt"]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Safe integers

Parse one integer per nonblank line. Ignore lines that int cannot convert. Preserve valid values in order, including negative values and zero. Catch only conversion errors. The result is a list of observations, so repeated values should remain repeated.

A worked call to `integers` supplies `["3\nbad\n0"]` and should produce `[3,0]`. Compare it with `[""]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### CSV names

Read a CSV table with a name column and return its nonempty name fields in encounter order. Quoted commas are valid inside a name. Select columns by header rather than physical position. A parser that searches only the first column cannot support reordered fields.

A worked call to `names` supplies `["name\nMira\nLi\n"]` and should produce `["Mira","Li"]`. Compare it with `["name\n"]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Safe JSON object

Decode JSON and return its top-level object. Return an empty dictionary for malformed JSON or any other top-level type. Syntactically valid JSON still needs a shape check. A top-level array cannot satisfy an interface that promises a mapping.

A worked call to `object_or_empty` supplies `["{\"x\":0}"]` and should produce `{"x":0}`. Compare it with `["[]"]`, for which the contract gives `{}`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Operations log analyzer

A support desk exports one text line per event. A valid line starts with INFO, WARN or ERROR, followed by a space and a nonblank message. Strip outer whitespace before parsing and trim the message. Skip malformed records while preserving the relative order of good events. The desk needs counts, selected messages and a compact quality report.

Return a dictionary counting valid events by level. Include only observed levels. Level names are case-sensitive. Validate a record before incrementing. A line containing just a recognized level is incomplete.

Return messages from valid records matching level exactly. Preserve embedded spaces inside a message. Split at the first literal space. Using a split that consumes all whitespace can change the original message.

Return [valid count, invalid count] over nonblank physical lines. Blank lines contribute to neither count. Keep a count of considered lines separate from the count of accepted events. This makes rejected records visible without polluting the operational totals.

## Common mistakes

- Opening a workspace file in write mode truncates its existing contents. Use a read-only mode for analysis.
- Splitting CSV at commas corrupts quoted fields. Let the CSV parser interpret the record boundaries.
- An empty dictionary can mean a valid empty object or the recovery value for malformed input. Document which distinction the caller needs.
- Catching every exception can conceal a program defect unrelated to malformed data. Keep the handler narrow.
- A line with a recognized severity and no message is incomplete. Check the entire record before counting it.

## End-of-file check

Try a file whose last record has no trailing newline. Read it using iteration and compare it with the same file after appending a newline. Both files contain the same final event, and a parser should count it exactly once.

## Summary

Reliable parsing has several stages. Obtain text from the agreed source, interpret its format, validate its structure and only then count or aggregate values. A context manager controls resource lifetime, while a specific exception handler controls recovery from an expected defect. Decide what information a rejected record should contribute to a quality report. For the operations log, blank lines are outside the population and malformed nonblank lines belong in the rejected count. That distinction makes it possible to reconcile the totals with the original export.

## Self-check questions

1. Why does a with block help when reading a file?
2. How can a quoted comma change manual parsing?
3. What is the difference between invalid JSON and an unexpected JSON type?
4. Why is an invalid measurement different from zero?
5. How can quality reporting include a rejected line without treating it as an event?

