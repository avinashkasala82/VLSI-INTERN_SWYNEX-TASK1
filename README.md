Specify Logic: Simulated Digital Controller (Task 01)

Project Description

Practice project using the supplied synthetic data.

This project implements a simple digital controller using Boolean logic.

Note: This is a practice project and not a real client system.

Specification

Inputs:

- "reset" (1 bit)
- "enable" (1 bit)
- "input_a" (1 bit)
- "input_b" (1 bit)

Output:

- "y" (1 bit)

Boolean Logic Equation

The output is defined as:

y = (NOT reset) AND enable AND input_a AND input_b

Truth Table

reset| enable| input_a| input_b| y
1| X| X| X| 0
0| 0| X| X| 0
0| 1| 0| X| 0
0| 1| 1| 0| 0
0| 1| 1| 1| 1

"X" represents Don't Care.

The complete 16-row truth table is provided in the "truth-table.csv" file.

Expected Behaviour

1. When "reset = 1", output "y = 0".
2. When "enable = 0", output "y = 0".
3. When "input_a = 0", output "y = 0".
4. When "input_b = 0", output "y = 0".
5. Output "y = 1" only when reset is 0 and all other inputs are 1.

Project Files

- "README.md" – Project description and logic specification.
- "truth-table.csv" – Complete truth table.
- "validation-template.csv" – Validation test template.
- "validate.py" – Python validation script.
- "test-log.txt" – Test execution log.

Conclusion

The digital controller follows the specified Boolean logic equation. The output becomes HIGH only when all required conditions are satisfied.

