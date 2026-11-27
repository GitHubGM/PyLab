# Test and repair the billing module

A billing service has shipped an incorrect tier rule. Repair billing.py, connect the charge adapter, and design a small parametrized pytest suite. Within the permitted domain of zero through fifty whole units, zero costs nothing. Every nonempty order costs a setup fee of five plus two per unit for the first ten units and one per additional unit. The tests you design are graded separately from the repaired calculation. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Repaired invoice

`charge(units)`

Return the cost for an integer from zero through fifty inclusive. Delegate this interface to the repaired invoice function in billing.py.

Separate the defect repair from the tests that expose it. An incorrect implementation can agree with the contract over an entire tier.

Input `[0]` → return `0`  
Input `[2]` → return `9`

## 2. Parametrized tests

`test_vectors()`

Return between one and sixty [units, expected] pairs for your pytest test. Every pair must be correct. Earn coverage credit when this same suite rejects faulty fee or tier behavior. Use only the published integer domain.

The same submitted vectors drive pytest and independent grader comparisons. Choosing only examples below the price transition cannot expose every plausible defect.

Input `[]` → a suite that passes the correct implementation and detects the specified fault  
Input `[]` → a suite that passes the correct implementation and detects the specified fault


## Implementation contract

Edit billing.py and main.py. The test module test_billing.py uses pytest.mark.parametrize with the cases returned by test_vectors(). Install the course pytest pin and use Run to execute test_billing.py. Check and Submit independently replay the same vectors on correct and faulty implementations. False expectations invalidate the proposed suite.

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
