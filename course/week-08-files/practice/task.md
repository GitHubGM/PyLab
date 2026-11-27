# Files, CSV, JSON and exceptions practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Read supplied text

`read_lines(filename)`

Open the named UTF-8 workspace file using a context manager and return its lines without newline markers. Preserve interior blank lines. If the file is absent, return an empty list. Other errors should remain visible. The supplied files include morning.txt, empty.txt and single.txt.

A trailing line terminator ends a line without creating a new record. Internal empty lines may carry information.

Input `["morning.txt"]` → return `["a","","b"]`  
Input `["empty.txt"]` → return `[]`

## 2. Safe integers

`integers(text)`

Parse one integer per nonblank line. Ignore lines that int cannot convert. Preserve valid values in order, including negative values and zero.

Catch only conversion errors. The result is a list of observations, so repeated values should remain repeated.

Input `["3\nbad\n0"]` → return `[3,0]`  
Input `[""]` → return `[]`

## 3. CSV names

`names(text)`

Read a CSV table with a name column and return its nonempty name fields in encounter order. Quoted commas are valid inside a name.

Select columns by header rather than physical position. A parser that searches only the first column cannot support reordered fields.

Input `["name\nMira\nLi\n"]` → return `["Mira","Li"]`  
Input `["name\n"]` → return `[]`

## 4. Safe JSON object

`object_or_empty(text)`

Decode JSON and return its top-level object. Return an empty dictionary for malformed JSON or any other top-level type.

Syntactically valid JSON still needs a shape check. A top-level array cannot satisfy an interface that promises a mapping.

Input `["{\"x\":0}"]` → return `{"x":0}`  
Input `["[]"]` → return `{}`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
