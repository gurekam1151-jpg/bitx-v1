import sys

# -----------------------
# STATE
# -----------------------
vars = {}

# -----------------------
# CLI
# -----------------------
args = sys.argv[1:]

if len(args) == 0:
    print("Usage: bitx run file.bx")
    sys.exit(1)

if args[0] == "run":
    if len(args) < 2:
        print("Usage: bitx run file.bx")
        sys.exit(1)
    file = args[1]
else:
    file = args[0]

# -----------------------
# LOAD FILE
# -----------------------
try:
    with open(file, "r") as f:
        lines = [l.strip() for l in f if l.strip() and not l.startswith("#")]
except FileNotFoundError:
    print(f"Error: file not found -> {file}")
    sys.exit(1)

# -----------------------
# HELPERS
# -----------------------

def eval_expr(expr):
    for k in vars:
        expr = expr.replace(k, str(vars[k]))
    try:
        return eval(expr)
    except:
        return expr

def ascii_decode(expr):
    expr = expr.replace("txt", "").replace("(", "").replace(")", "")
    parts = expr.split("+=")

    for p in parts:
        p = p.replace("=", "").replace(".", "").strip()
        if p.isdigit():
            print(chr(int(p)), end="")
    print()

def eval_condition(cond):
    cond = cond.replace(" ", "")
    for k in vars:
        cond = cond.replace(k, str(vars[k]))
    try:
        return eval(cond)
    except:
        return False

def draw_triangle(a, b):
    a = int(eval_expr(a))
    b = int(eval_expr(b))
    size = max(a, b)

    for i in range(size):
        print(" " * (size - i) + "/" + "  " * i + "\\")
    print("/" + "__" * size + "\\")

# -----------------------
# EXECUTION
# -----------------------
i = 0

while i < len(lines):
    line = lines[i]

    # -------------------
    # MODULE SYSTEM
    # -------------------
    if line.startswith("add.mod"):
        start = line.find("{")
        end = line.find("}")

        if start != -1 and end != -1:
            mod = line[start+1:end].strip()
            vars[f"mod_{mod}"] = True

    # -------------------
    # VARIABLES
    # -------------------
    elif "=" in line and not line.startswith("print") and not line.startswith("txt"):
        name, value = line.split("=")
        vars[name.strip()] = eval_expr(value.strip())

    # -------------------
    # INPUT
    # -------------------
    elif line.startswith("input"):
        name = line.split()[1]
        vars[name] = int(input(f"{name}: "))

    # -------------------
    # PRINT
    # -------------------
    elif line.startswith("print"):
        content = line.replace("print", "").strip()

        if content.startswith('"') and content.endswith('"'):
            print(content[1:-1])
        else:
            print(eval_expr(content))

    # -------------------
    # TXT ASCII MODE
    # -------------------
    elif line.startswith("txt"):
        ascii_decode(line)

    # -------------------
    # IF BLOCK
    # -------------------
    elif line.startswith("if"):
        condition = line[2:].strip()

        if eval_condition(condition):
            i += 1
        else:
            while i < len(lines) and lines[i] != "end":
                i += 1

    # -------------------
    # REPEAT LOOP
    # -------------------
    elif line.startswith("repeat_for"):
        start = line.find("(")
        end = line.find(")")
        times = int(line[start+1:end])

        block = []
        i += 1

        while i < len(lines) and lines[i] != "end":
            block.append(lines[i])
            i += 1

        for _ in range(times):
            j = 0
            while j < len(block):
                lines.insert(i + 1 + j, block[j])
                j += 1

    # -------------------
    # DRAW SYSTEM
    # -------------------
    elif line.startswith("draw["):
        # module check
        if not vars.get("mod_draw", False):
            print("Error: draw module not enabled (use add.mod {draw})")
            i += 1
            continue

        inside = line[line.find("[")+1:line.find("]")].split(",")

        func = inside[0].strip()
        a = inside[1].strip() if len(inside) > 1 else ""
        b = inside[2].strip() if len(inside) > 2 else ""

        if func == "triangle":
            draw_triangle(a, b)

    # -------------------
    # HOLD
    # -------------------
    elif line.startswith("draw.hold"):
        input("\n[BitX paused] Press Enter...")

    i += 1
