# =====================================================================
#  BUILD A CPU FROM LOGIC GATES
# =====================================================================
#  THE RULE: inside the CPU functions you write, you may ONLY use the
#  gate functions below (AND, OR, NOT, XOR, NAND) and MUX / mux4.
#  NO  +  -  *  &  |  if  not  and  or   inside your functions.
#  (Lists, loops, range(4) and indexing like A[0] are fine.)
#
#  BIT ORDER: numbers are lists of 4 bits, LEAST significant bit FIRST.
#      5  ->  [1, 0, 1, 0]        3  ->  [1, 1, 0, 0]
#  OPCODES are written like the table: (high bit, low bit)
#      ADD = (0, 0)   SUB = (0, 1)   AND_OP = (1, 0)   XOR_OP = (1, 1)
#
#  Press Run. The checker at the bottom tells you what to fix next.
# =====================================================================


# ---------------- GATES (given, do not change) ----------------------
def AND(a, b):  return 1 if (a == 1 and b == 1) else 0
def OR(a, b):   return 1 if (a == 1 or b == 1) else 0
def NOT(a):     return 0 if a == 1 else 1
def XOR(a, b):  return 1 if a != b else 0
def NAND(a, b): return NOT(AND(a, b))

def MUX(sel, a, b):
    """A switch: returns a if sel is 0, returns b if sel is 1."""
    return OR(AND(NOT(sel), a), AND(sel, b))

def mux4(op, a, b, c, d):
    """Picks ONE of four bits using a 2-bit opcode op = (high, low).
       (0,0) -> a   (0,1) -> b   (1,0) -> c   (1,1) -> d"""
    return MUX(op[0], MUX(op[1], a, b), MUX(op[1], c, d))


# ------------- HELPERS (given; they live OUTSIDE the CPU) -----------
def to_bits(n):
    """Number 0-15 -> list of 4 bits, least significant first."""
    return [(n >> i) & 1 for i in range(4)]

def to_int(bits):
    """List of 4 bits (least significant first) -> number."""
    return sum(bit << i for i, bit in enumerate(bits))

bits = to_bits            # short name, handy for testing

ADD, SUB, AND_OP, XOR_OP = (0, 0), (0, 1), (1, 0), (1, 1)


# =====================================================================
#  YOUR PART: checkpoints 1 to 5
# =====================================================================

# ---- CHECKPOINT 1 ---------------------------------------------------
def full_adder(a, b, cin):
    """Add three single bits. Return (sum_bit, carry_out).
       Hints:  sum       = a XOR b XOR cin
               carry_out = (a AND b) OR (cin AND (a XOR b))"""
    # TODO
    return None


# ---- CHECKPOINT 2 ---------------------------------------------------
def adder4(A, B, cin):
    """Add two 4-bit numbers (lists, least significant bit first).
       Return a list of 4 bits. Any carry out of the top bit is dropped.
       Hint: chain four full_adders; each carry_out becomes the next cin."""
    # TODO
    return None


# ---- CHECKPOINT 3 ---------------------------------------------------
def subtract4(A, B):
    """Return A - B as 4 bits.
       Hint: A - B  =  A + (every bit of B flipped) + 1
             so reuse adder4, flip B with NOT, and set cin to 1."""
    # TODO
    return None


# ---- CHECKPOINT 4 ---------------------------------------------------
def and4(A, B):
    """Bitwise AND of two 4-bit numbers: AND each pair of bits."""
    # TODO
    return None

def xor4(A, B):
    """Bitwise XOR of two 4-bit numbers: XOR each pair of bits."""
    # TODO
    return None


# ---- CHECKPOINT 5 ---------------------------------------------------
def alu(op, A, B):
    """The calculator inside the CPU.
       Compute ALL four results (add, subtract, and, xor), then for each
       of the 4 bit positions use mux4(op, ...) to pick the right one.
       op is ADD, SUB, AND_OP or XOR_OP.  Return a list of 4 bits."""
    # TODO
    return None


# =====================================================================
#  THE CPU (given): each loop pass is one clock tick
# =====================================================================
def run(program):
    """program is a list like [(ADD, 5), (ADD, 3), (SUB, 2)]
       Starts with ACC = 0, applies every instruction, returns ACC."""
    acc = [0, 0, 0, 0]
    for op, number in program:
        acc = alu(op, acc, to_bits(number))
    return to_int(acc)


# =====================================================================
#  YOUR PROGRAM (final task): write 3+ instructions, predict the answer,
#  then run it on your CPU.
# =====================================================================
my_program = [(ADD, 5), (ADD, 3), (SUB, 2)]       # change me!


# =====================================================================
#  CHECKER (do not edit below this line)
# =====================================================================
import ast, inspect, textwrap

def _rule_check():
    forbidden = {ast.BinOp: "an operator like + - & |", ast.UnaryOp: "not / minus",
                 ast.BoolOp: "and / or", ast.If: "if", ast.IfExp: "if/else",
                 ast.AugAssign: "+= style operator", ast.Compare: "a comparison"}
    problems = []
    for f in (full_adder, adder4, subtract4, and4, xor4, alu):
        try:
            lines, start = inspect.getsourcelines(f)
            tree = ast.parse(textwrap.dedent("".join(lines)))
        except Exception:
            return None
        for node in ast.walk(tree):
            for kind, name in forbidden.items():
                if isinstance(node, kind):
                    problems.append(f"{f.__name__}, line {start + node.lineno - 1}: uses {name}")
    return problems

def _try(fn, *args):
    try:
        return fn(*args)
    except Exception as e:
        return f"error: {e}"

def _bits_ok(res):
    return isinstance(res, list) and len(res) == 4 and all(x in (0, 1) for x in res)

def _t1():
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                t = a + b + c
                r = _try(full_adder, a, b, c)
                if not (isinstance(r, (tuple, list)) and len(r) == 2 and tuple(r) == (t % 2, t // 2)):
                    return f"full_adder({a}, {b}, {c}) should give ({t % 2}, {t // 2}) but gave {r}"

def _t2():
    for a in range(16):
        for b in range(16):
            for c in (0, 1):
                r = _try(adder4, to_bits(a), to_bits(b), c)
                if not _bits_ok(r) or to_int(r) != (a + b + c) % 16:
                    return f"adder4({to_bits(a)}, {to_bits(b)}, {c}) should add up to {(a + b + c) % 16} but gave {r}"

def _t3():
    for a in range(16):
        for b in range(16):
            r = _try(subtract4, to_bits(a), to_bits(b))
            if not _bits_ok(r) or to_int(r) != (a - b) % 16:
                return f"{a} - {b} should be {(a - b) % 16} but subtract4 gave {r}"

def _t4():
    for a in range(16):
        for b in range(16):
            for name, f, e in (("and4", and4, a & b), ("xor4", xor4, a ^ b)):
                r = _try(f, to_bits(a), to_bits(b))
                if not _bits_ok(r) or to_int(r) != e:
                    return f"{name}({to_bits(a)}, {to_bits(b)}) should be {to_bits(e)} but gave {r}"

def _t5():
    ops = ((ADD, "ADD", lambda a, b: (a + b) % 16), (SUB, "SUB", lambda a, b: (a - b) % 16),
           (AND_OP, "AND", lambda a, b: a & b), (XOR_OP, "XOR", lambda a, b: a ^ b))
    for op, name, f in ops:
        for a in range(16):
            for b in range(16):
                r = _try(alu, op, to_bits(a), to_bits(b))
                if not _bits_ok(r) or to_int(r) != f(a, b):
                    return f"alu({name}, {a}, {b}) should give {f(a, b)} but gave {r}"

def check():
    steps = [("1  full_adder", _t1), ("2  adder4", _t2), ("3  subtract4", _t3),
             ("4  and4 / xor4", _t4), ("5  alu", _t5)]
    print("=" * 50)
    for name, test in steps:
        err = test()
        if err:
            print(f"Checkpoint {name:<16} FAILED")
            print("   ->", err)
            print("\nFix this one first, then press Run again.")
            return
        print(f"Checkpoint {name:<16} PASSED")
    print("-" * 50)
    problems = _rule_check()
    if problems is None:
        print("(Could not check the no-+-no-if rule here. Your teacher will check.)")
    elif problems:
        print("Rule check: you used something forbidden:")
        for p in problems:
            print("   ->", p)
        print("Rewrite using only gates (AND OR NOT XOR NAND, MUX, mux4).")
        return
    else:
        print("Rule check: PASSED (gates only)")
    print("-" * 50)
    print("YOUR CPU WORKS!")
    print("Your program:", my_program)
    print("Result      :", run(my_program), "   <- does it match your prediction?")
    print("Now write one sentence: what surprised you?")

if __name__ == "__main__":
    check()
