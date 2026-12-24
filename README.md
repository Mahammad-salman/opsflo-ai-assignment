# OpsFlo AI Developer Intern Technical Assessment

## Overview

This repository contains my implementation of two selected tasks from the OpsFlo AI Developer Intern Technical Assessment.

### Selected Tasks
- **Task 1 – Intelligent Maintenance Agent**
- **Task 5 – Structured Tool Calling & Function Execution**

The projects demonstrate LLM integration, structured outputs, input validation, database persistence, safe function execution, and automated testing.

## Technology Stack

- Python
- Ollama
- Llama 3.2 (3B)
- Pydantic
- SQLite
- JSON
- unittest

## Project Structure

```text
opsflo-ai-assignment/
├── task-1-maintenance-agent/
│   ├── main.py
│   ├── classifier.py
│   ├── database.py
│   ├── prompt.py
│   ├── models.py
│   ├── database/
│   └── tests/
├── task-5-tool-calling/
│   ├── main.py
│   ├── llm_handler.py
│   ├── schemas.py
│   ├── functions.py
│   ├── executor.py
│   ├── logger.py
│   ├── test_tools.py
│   ├── logs/
│   ├── outputs/
│   └── README.md
├── documentation/
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- Ollama installed locally
- Llama 3.2 (3B) model downloaded
- Python dependencies installed

## Setup

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
pip install -r task-5-tool-calling/requirements.txt
```

Download the Ollama model:

```powershell
ollama pull llama3.2:3b
```

Ensure Ollama is running before executing the applications.

## Task 1 – Intelligent Maintenance Agent

The maintenance agent processes maintenance complaints, classifies them, validates structured information, and stores maintenance records in SQLite.

Run:

```powershell
python task-1-maintenance-agent/main.py
```

Run Task 1 automated tests:

```powershell
python -m unittest discover -s task-1-maintenance-agent/tests -v
```

## Task 5 – Structured Tool Calling & Function Execution

The tool-calling agent uses an LLM to select from three predefined Python functions:

1. `calculate_downtime`
2. `estimate_repair_cost`
3. `generate_summary`

Tool arguments are validated using Pydantic before execution. Only registered Python functions are allowed to execute. The system logs model decisions, arguments, validation results, execution status, and final responses.

Run:

```powershell
python task-5-tool-calling/main.py
```

Run Task 5 automated tests from the Task 5 directory:

```powershell
cd task-5-tool-calling
python -m unittest test_tools -v
```

## Testing Status

### Task 1
- Automated unit tests: 7 passed

### Task 5
- Automated unit tests: 7 passed
- Downtime calculation manually verified
- Repair cost calculation manually verified
- Maintenance report summary manually verified
- General question without tool execution manually verified
- JSON execution logging verified

## Documentation

Additional technical documentation is available in the `documentation/` directory.

Task-specific implementation details, setup, examples, limitations, and future improvements are documented in each task's README.

## Safety and Validation

- Structured outputs are validated before processing.
- Tool execution is restricted to predefined trusted Python functions.
- LLM-generated code is never executed.
- Invalid arguments and unknown tools are rejected.
- Execution logs are stored for traceability.

## Author

Mahammad Salman

## Repository

GitHub: https://github.com/Mahammad-salman/opsflo-ai-assignment
