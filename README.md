
# ai-studio-bootcamp

My AI Studio Bootcamp project.

## Day 1: Setup
- Set up the development environment.
- Configured Git and GitHub.

## Day 2: Python Engineering

### Project: Ticket Validator

Built a Python package to validate AMC service tickets stored in a CSV file.

### Technologies Used
- Python 3.12
- Pydantic
- Pytest
- uv

### Validation Rules
- Ticket ID must be greater than zero.
- Customer name cannot be empty.
- Issue description cannot be empty.
- Priority must be Low, Medium, or High.

### Running the Project

```bash
uv run python -m ticket_validator.csv_validator
```

### Running Tests

```bash
uv run pytest -v
```

### Test Results
All 5 automated tests passed successfully.

