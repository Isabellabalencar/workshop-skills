# Python Coding Standards

## Naming Conventions
- Functions must use snake_case.
- Variables must use snake_case.
- Classes must use PascalCase.
- Constants must use UPPER_CASE.

## Documentation
- Functions must include docstrings.
- Parameters must include type annotations.
- Functions must include return type annotations.

## Error Handling
- Validate input before processing.
- Handle predictable exceptions.
- Avoid bare except statements.
- Avoid silently ignoring errors.

## Security
- Never hardcode passwords or API keys.
- Never expose sensitive data in logs.
- Validate external input.

## Business Rules
- Financial functions must reject negative values.
- Error messages must be written in English.
- Functions should return results instead of printing them.
