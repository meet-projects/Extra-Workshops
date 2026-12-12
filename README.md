# Build a CPU from Logic Gates

Y1 Winter Meetconf 2026

## Your mission

Build a working **4-bit CPU in Python** that can add, subtract, AND and XOR. Then write your own program and run it on the CPU you built.

In the end you will have a program running on a CPU made of nothing but logic gates.

## The one rule

Inside the functions you write, you may **only** use these gates: `AND`, `OR`, `NOT`, `XOR`, `NAND` (plus the given `MUX` and `mux4`, which you can google).

**Not allowed** inside your functions: `+`  `-`  `*`  `&`  `if`  `and`  `or`  `not`

Allowed: lists, loops, `range(4)`, and indexing like `A[0]`. The checker scans your code and tells you if you break the rule.

## Cheat sheet

**Gates** (inputs A and B, output shown):

| A | B | AND | OR | XOR | NAND |
|---|---|-----|----|-----|------|
| 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 |

**NOT:** flips the bit. NOT 0 = 1, NOT 1 = 0.

**Binary (4 bits):** place values are 8, 4, 2, 1. So 5 = 0101 (4 + 1) and 6 = 0110 (4 + 2).

**Bit order in code:** the **least significant bit comes first**.

- 5 is `[1, 0, 1, 0]`
- 3 is `[1, 1, 0, 0]`

**Adding one column (full adder):** inputs a, b and a carry-in `cin`.

- `sum = a XOR b XOR cin`
- `carry_out = (a AND b) OR (cin AND (a XOR b))`

**Subtraction trick:** `A - B = A + (every bit of B flipped) + 1`

Example, 6 - 2 in 4 bits: 0110 + 1101 + 1 = 10100. Drop the extra top bit and you get 0100 = 4.

**Opcodes** (written high bit first, as in this table, check them in google):

| Opcode | Name in code | Operation |
|--------|--------------|-----------|
| 00 | `ADD` | ACC = ACC + number |
| 01 | `SUB` | ACC = ACC - number |
| 10 | `AND_OP` | ACC = ACC AND number |
| 11 | `XOR_OP` | ACC = ACC XOR number |

## How to start

1. Check that Python 3 is installed: open a terminal and type `python --version` (on Mac or Linux, `python3 --version`). If it is missing, install it from [python.org](https://www.python.org/downloads/).
2. Get the starter code: download [`cpu_starter.py`](cpu_starter.py) from this repo (or clone it with `git clone`), and save your copy as `cpu_(your NAME).py`.
3. Run it (for example `python cpu_starter.py` in a terminal, or the Run button in your editor). You will see that checkpoint 1 fails. That is normal.
4. Work on one checkpoint at a time. After each one, **save the file** and run it again. The checker tells you if you passed the challenge or not.

## The 5 checkpoints

### Checkpoint 1: `full_adder(a, b, cin)`

Return a pair `(sum_bit, carry_out)`. Use the formulas from the cheat sheet.

### Checkpoint 2: `adder4(A, B, cin)`

Add two 4-bit numbers by chaining four full adders. The carry-out of one becomes the carry-in of the next. Return a list of 4 bits. Test it: 5 + 3 should give 8.

### Checkpoint 3: `subtract4(A, B)`

Reuse `adder4`. Flip every bit of B with `NOT`, and set the carry-in to 1. Return a list of 4 bits. Test it: 6 - 2 should give 4.

### Checkpoint 4: `and4(A, B)` and `xor4(A, B)`

Apply the gate to each pair of bits: the first bit of A with the first bit of B, and so on for all 4 bits. Each function returns a list of 4 bits.

### Checkpoint 5: `alu(op, A, B)`

Compute all four results (add, subtract, and, xor). Then, for each of the 4 bit positions, use `mux4(op, add_bit, sub_bit, and_bit, xor_bit)` to pick the right one. Return a list of 4 bits.

## Final task

Write your own program with **at least 3 instructions**, **predict the answer first**, then run it. Change `my_program` in the code, for example:

```python
my_program = [(ADD, 5), (ADD, 3), (SUB, 2)]   # should give 6
```

Try to use all four operations in one program.

## Stretch challenges (if you finish early)

- Add a **zero flag**: a bit that is 1 when the result is 0, using only gates.
- Extend the CPU to **8 bits**.
- Add a **jump or loop instruction**.
- Build a **flip-flop from NAND gates** (this is how computers remember things).

## Stuck?

- Print your bits: `print(to_bits(5))` should show `[1, 0, 1, 0]`.
- Most bugs are **bit order**: least significant bit first.
- Read the failure message from the checker. It tells you the exact input that went wrong.
- Ask a neighbor.

## Starter code

The full starter file is [`cpu_starter.py`](cpu_starter.py). Only edit the parts marked `TODO`, and `my_program`.
