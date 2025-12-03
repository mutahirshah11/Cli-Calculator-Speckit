# CLI Contract

## Command
`python src/cli.py [expression]`

## Arguments
- `expression`: A quoted string containing the mathematical expression (e.g., `"2 + 2"`).

## Output (stdout)
- On Success: The result as a number, printed on a single line.
  - Example: `4.0`
  - Example: `3.3333333333333335`

## Errors (stderr)
- On Error: A descriptive error message starting with "Error: ".
  - Example: `Error: Division by zero`
  - Example: `Error: Invalid character 'a' at position 4`

## Exit Codes
- `0`: Success
- `1`: Application Error (Invalid input, Math error)
