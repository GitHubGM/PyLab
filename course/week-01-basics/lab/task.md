# Field station unit converter

A weather station sends distance, temperature and duration readings in different units. Produce three independent conversions that a field technician can call from a worksheet. The inputs already have the units named by the interfaces. All numeric inputs are finite. The technician needs full precision for the two numeric outputs and a fixed label for the human-readable receipt. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Convert distance

`kilometres(metres)`

Return the number of kilometres in the given metres, using 1000 metres per kilometre. A signed input represents displacement.

Changing the unit changes the size of the number. A one metre movement must be considerably less than one kilometre.

Input `[1250]` → return `1.25`  
Input `[0]` → return `0`

## 2. Convert temperature

`fahrenheit(celsius)`

Return the Fahrenheit temperature using nine fifths of the Celsius value plus 32.

The zero points of the scales differ. Apply the scale factor first and then add the offset. Freezing and boiling water give two familiar calibration readings.

Input `[0]` → return `32`  
Input `[100]` → return `212`

## 3. Print a duration label

`duration_label(seconds)`

Return a string with the duration in minutes to two decimal places, followed by one space and min. Input seconds are nonnegative.

A label has a different purpose from the numeric conversions. Choose the return type according to the reader of the result.

Input `[90]` → return `"1.50 min"`  
Input `[0]` → return `"0.00 min"`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
