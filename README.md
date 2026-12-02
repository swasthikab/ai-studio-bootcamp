

# AI Studio Bootcamp

## About
This repository contains my daily tasks and practical work from the AI Studio 30-Day Bootcamp.

## Goals
- Learn Git and GitHub.
- Understand Python project setup.
- Practice branching and commits.
- Collaborate with team members using Pull Requests.

## Tools Used
- Python 3.12
- Git
- GitHub
- VS Code
- uv

## Project Structure
- README.md - Project documentation
- .gitignore - Files ignored by Git
- .env.example - Example environment configuration

## Day 1: Setup

- Installed Python, Git and uv.
- Created a GitHub repository.
- Cloned the repository locally.
- Created a feature branch.
- Practiced Git add and commit commands.
- Configured the development environment.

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

## Day 3: Data Wrangling and SQL

### Project: Vendor Payments Analysis

Worked with a synthetic vendor payments dataset using Python, Pandas, and PostgreSQL.

### Technologies Used
- Python
- Pandas
- PostgreSQL
- Docker
- uv

### Dataset
- Loaded vendor payment data from a CSV file.
- Analysed 20 records belonging to 4 vendors.
- Checked missing values and converted date columns.
- Identified pending and late payments.

### Pandas Operations
- Used `read_csv()` to load the CSV dataset.
- Used `groupby()` to calculate vendor-wise totals.
- Used `merge()` to combine vendor details and payment details.
- Used date conversion and filtering to analyse late payments.

### SQL Queries
Completed 10 business queries, including:
- Top vendors by total paid amount.
- Duplicate invoice detection.
- Monthly payment totals.
- Late payment analysis.
- Pending and overdue invoices.
- Average invoice amount per vendor.
- Highest-value invoice.
- Invoice count per vendor.
- Payment totals by status.

### Database Indexing
- Created an index on the `vendor_id` column.
- Used `EXPLAIN` before and after creating the index.
- Observed that PostgreSQL continued to use Sequential Scan for the small dataset.

### Key Findings
- ABC Supplies had the highest paid amount of ₹44,000.
- Two duplicate invoices were identified.
- Four pending invoices totalled ₹33,000.
- Eight late payment records were identified.

### Project Files
- `data/vendor_payments.csv` – Dataset.
- `explore_data.py` – Pandas data exploration.
- `queries.sql` – SQL business queries.
- `insights.md` – Analysis findings.

## Day 4 – LLM APIs and Token Economics

### What I Did
- Built a Python-based CLI chatbot using the Anthropic API.
- Implemented streaming responses and conversation history.
- Added system prompts and temperature settings.
- Implemented retry logic for rate-limit and server errors.
- Created token usage and estimated cost logging using CSV.

### What I Learned
- Difference between system and user prompts.
- How tokens and context windows work.
- How streaming responses work.
- How temperature affects AI responses.
- Why longer conversations increase token usage and cost.
- How retry mechanisms handle temporary API errors.

### Blocked
- Live API testing is pending because API credits are not available.
