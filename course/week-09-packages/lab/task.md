# Formatted stock report using Rich

A technician prints a compact stock report for a narrow terminal and archives the same report as plain text. Build the data in sorted product order, format quantities and render using a Rich Console directed to a string buffer. The archived report must preserve literal brackets in product names. Inputs are short enough to fit a width of eighty columns. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Prepare rows

`report_rows(stock)`

Return a sorted list of [product, quantity] pairs, ordered by product name. Preserve zero quantities.

Ordering is a data decision shared by the printed and archived versions. A zero balance is useful information to the technician.

Input `[{"b":2,"a":0}]` → return `[["a",0],["b",2]]`  
Input `[{}]` → return `[]`

## 2. Format a row

`row_text(product, quantity)`

Return the literal product name, a space, a vertical bar, another space and the integer quantity.

Use a consistent separator. The returned line serves both the screen renderer and a plain-text archive.

Input `["pen",4]` → return `"pen | 4"`  
Input `["[a]",0]` → return `"[a] | 0"`

## 3. Render report

`render_report(stock)`

Return a Rich-rendered string beginning with STOCK and a newline, then one formatted row and newline per product. Disable color, markup, emoji and highlighting. Width is 80.

A newline belongs to the archived format. If a printed report looks right but a comparison fails, inspect its representation to reveal spaces and line endings.

Input `[{"pen":3}]` → return `"STOCK\npen | 3\n"`  
Input `[{}]` → return `"STOCK\n"`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
