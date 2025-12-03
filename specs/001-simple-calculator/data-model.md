# Data Model & Internal Structures

Since this is a stateless CLI tool, the "Data Model" refers to the internal data structures used during processing.

## Entities

### 1. Token
Represents a single atomic unit of the expression.
- **Type**: Enum (`NUMBER`, `OPERATOR`, `LPAREN`, `RPAREN`, `EOF`)
- **Value**: `str` (e.g., "+", "42.5") or `float`

### 2. Expression (Input)
- **Raw**: `str` (e.g., "2 + 2")
- **Sanitized**: `str` (whitespace removed)
- **Tokenized**: `List[Token]`

### 3. Result (Output)
- **Value**: `float` (if successful)
- **Error**: `str` (if failed, e.g., "Division by zero")

## Logic Flow
`Input String` -> `Tokenizer` -> `List[Token]` -> `Parser/Evaluator` -> `Result`
