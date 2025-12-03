# Research & Architecture Decisions

## 1. Technology Stack
- **Language**: Python 3 (Latest stable)
- **Interface**: CLI (Command Line Interface)
- **Libraries**: Standard Library only (`argparse`, `math`, `unittest`). No external dependencies (keeps it "Simple").

## 2. Calculation Engine Strategy
### Option A: `eval()`
- **Pros**: Extremely simple (1 line of code).
- **Cons**: **Security risk** (can execute arbitrary code), hard to customize error messages.
- **Verdict**: **REJECTED**.

### Option B: Shunting-yard Algorithm / Recursive Descent
- **Pros**: Safe, robust, allows fine-grained error handling (e.g., "Division by zero", "Invalid syntax"), extensible.
- **Cons**: More code to write.
- **Verdict**: **ACCEPTED**. We will implement a basic Tokenizer and a Parser (Shunting-yard or simple precedence climbing) to evaluate expressions safely. This aligns with the Constitution's requirement for "Accuracy" and "Robustness".

## 3. numeric Precision
- **Choice**: `float` (standard IEEE 754).
- **Rationale**: The Spec allows approximations ("3.333"). `float` covers standard calculator needs. `Decimal` is better for finance but adds overhead and complexity for a "simple" version.

## 4. Project Structure
- Adheres to Constitution: "Strictly separating the calculation logic/engine from the user interface layer".
- `src/engine.py`: Core logic (tokenize, parse, calculate).
- `src/cli.py`: Handles arguments, I/O, formatting.
