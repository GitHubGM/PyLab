# Conditions and boolean logic practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Freezing alert

`freezing(celsius)`

Return a boolean indicating whether the reading is at or below freezing, defined as zero degrees Celsius.

An inclusive boundary makes zero a particularly informative test. Use a comparison directly to keep the result boolean.

Input `[4]` → return `false`  
Input `[0]` → return `true`

## 2. Gate admission

`admit(age, accompanied)`

Return whether a visitor may enter. Visitors aged sixteen or more enter independently. Younger visitors require an accompanying adult.

Separate the independent age rule from the accompanying-adult rule before joining them. Either one suffices for admission.

Input `[12,true]` → return `true`  
Input `[16,false]` → return `true`

## 3. Three-way label

`sign_label(number)`

Return negative, zero or positive as a lowercase string according to the sign of the input.

An explicit equality case prevents zero from inheriting a label intended for strictly positive readings.

Input `[-2]` → return `"negative"`  
Input `[0]` → return `"zero"`

## 4. Booking price

`booking(age, weekend)`

Return the integer ticket price. Children under twelve pay 3 every day. All other visitors pay 9 on weekends and 7 on weekdays.

The child rule takes precedence. Test one passenger to whom both the child and weekend descriptions apply.

Input `[7,true]` → return `3`  
Input `[12,false]` → return `7`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
