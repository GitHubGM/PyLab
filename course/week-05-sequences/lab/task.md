# Gradebook statistics

The department needs a small statistical report for a class. Preserve every student's original score and compute three separate measures. An empty class is a legitimate input during enrollment. Return JSON-friendly values so that a course page can display the result without parsing console text. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Class mean

`mean(scores)`

Return the arithmetic mean, or None for an empty list. Scores are finite numbers.

Zero represents a measured score. An empty class has no measured score, so its result must be distinguishable from a zero average.

Input `[[2,4,9]]` → return `5`  
Input `[[]]` → return `null`

## 2. Middle score

`median(scores)`

Return the central value after sorting or the mean of the two central values for even length. Return None for an empty list.

Construct the ordered view without changing the attendance order. Decide which positions matter before retrieving the corresponding observations.

Input `[[9,1,4]]` → return `4`  
Input `[[8,2]]` → return `5`

## 3. Student ranks

`ranks(scores)`

Return a rank for each original score. Rank equals one plus the number of scores strictly greater. Equal scores share the same rank.

A tie occupies multiple positions in the class. Counting strictly greater observations preserves the resulting gaps between rank numbers.

Input `[[7,9,7]]` → return `[2,1,2]`  
Input `[[]]` → return `[]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
