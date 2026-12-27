# 🔷 Specify Logic: Simulated Digital Controller (Task 01)

> **Practice Project | VLSI Design Internship | Digital Logic Design**

This project implements a simple digital controller using Boolean logic and supplied synthetic data. It demonstrates basic logic gate design, truth-table analysis and functional verification.

---

## 🟦 1. SPECIFICATION

**Inputs:**
- `reset` – 1 bit
- `enable` – 1 bit
- `input_a` – 1 bit
- `input_b` – 1 bit

**Output:**
- `y` – 1 bit

## 🟩 2. BOOLEAN LOGIC EQUATION

```text
y = (NOT reset) AND enable AND input_a AND input_b
```

## 🟨 3. TRUTH TABLE

| reset | enable | input_a | input_b | y |
|:---:|:---:|:---:|:---:|:---:|
| 1 | X | X | X | 0 |
| 0 | 0 | X | X | 0 |
| 0 | 1 | 0 | X | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |

**X = Don't Care**

The complete 16-row truth table is provided in `truth-table.csv`.

## 🟪 4. LOGIC GATES USED

- **NOT Gate:** Inverts the reset input.
- **AND Gate:** Combines all required input conditions.

## 🟦 5. CLOCK AND RESET ASSUMPTIONS

- One clock, `clk`; output `y` is registered on the rising edge.
- Reset is synchronous and active-high.
- Reset has priority over enable.
- When enable = 0, output y = 0.
- Each table row gives the output after the next rising clock edge.

## 🟧 6. INPUT CONSTRAINTS

Every input must be present and contain only binary values (0 or 1). Missing or invalid values are rejected.

## 🟩 7. WORKFLOW

1. Examined the supplied project files.
2. Identified the Boolean logic equation.
3. Prepared the truth table.
4. Designed the logic circuit.
5. Simulated the circuit using Logisim Evolution.
6. Executed Python validation.
7. Compared actual and expected outputs.
8. Saved the simulation and validation results.

## 🟥 8. LIMITATIONS

- Practice project using synthetic data.
- Basic digital logic implementation.
- No physical chip fabrication.
- No hardware timing analysis.

## 🟦 9. CONCLUSION

The project demonstrates the implementation of a digital controller using Boolean logic and fundamental logic gates. The design helps develop practical knowledge of truth tables, circuit simulation, functional verification and basic VLSI concepts.

---

**Software Used:** Logisim Evolution | Python | Excel

**Project Status:** Digital Logic Design and Simulation Practice
