# One-Shot TypeScript Prompt Formula
# A reusable prompt that turns one instruction into a whole strict-mode
# TypeScript project: role first, then hard constraints, then a verify loop.
# The [APP] placeholder is the only part that changes between projects.
import os

FORMULA = "Act as a senior TypeScript engineer and build [APP] as one strict-mode TypeScript project. Rules: no any, no implicit any, every function fully typed, no external package unless I name it, no file over 300 lines, favour pure functions, wrap every error in a typed Result, and keep console.log out of shipped code. Then verify: run tsc --noEmit and the full test suite, fix each failure, and repeat until both are green, then list the final files. Where a requirement is unclear, pick the narrowest type that fits and record the assumption in one line."
CHAR_LIMIT = 1000

def build_entry():
    formula = FORMULA.strip()
    if not formula:
        raise ValueError("formula must not be empty")
    if len(formula) > CHAR_LIMIT:
        raise ValueError(f"formula is {len(formula)} chars, over the {CHAR_LIMIT} limit")
    return formula

def write_entry():
    formula = build_entry()
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(formula + "\n")

if __name__ == "__main__":
    write_entry()
