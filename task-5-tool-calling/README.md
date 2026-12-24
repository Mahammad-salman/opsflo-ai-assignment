# Task 5 – Structured Tool Calling & Function Execution

## Overview

This project demonstrates an LLM-powered industrial maintenance assistant that selects predefined Python tools, generates structured arguments, validates inputs, executes trusted functions, and returns structured results.

The implementation uses a local Ollama model to avoid paid API usage.

## Architecture

User Request → LLM Tool Selection → Structured Arguments → Pydantic Validation → Python Tool Execution → LLM Final Response → JSON Execution Log

## Available Tools

### 1. calculate_downtime
Calculates financial loss caused by equipment downtime.

**Arguments**
- `hours`: Downtime duration in hours
- `cost_per_hour`: Cost of downtime per hour

**Formula**

`Total Downtime Cost = Hours × Cost Per Hour`

### 2. estimate_repair_cost
Estimates the total repair cost.

**Arguments**
- `parts_cost`: Total parts cost
- `labor_cost`: Total labor cost

**Formula**

`Total Repair Cost = Parts Cost + Labor Cost`

### 3. generate_summary
Generates a concise summary of a maintenance report.

**Argument**
- `report_text`: Maintenance report content

The current implementation uses deterministic sentence extraction rather than a second LLM call for summarization.

## Technology Stack

- Python
- Ollama
- Llama 3.2 (3B)
- Pydantic
- JSON logging
- unittest

## Project Structure

```text
task-5-tool-calling/
├── main.py
├── llm_handler.py
├── schemas.py
├── functions.py
├── executor.py
├── logger.py
├── test_tools.py
├── logs/
│   └── execution_logs.json
├── outputs/
└── README.md
```

## Setup

Install the project dependencies from the root requirements file:

```bash
pip install -r requirements.txt
```

Install Ollama and download the model:

```bash
ollama pull llama3.2:3b
```

Ensure Ollama is running locally.

## Run the Agent

From the project root:

```bash
python task-5-tool-calling/main.py
```

## Run Automated Tests

From the Task 5 folder:

```bash
python -m unittest test_tools -v
```

## Sample Requests

**Downtime calculation**

```text
Calculate downtime cost for 5 hours at 2000 rupees per hour
```

Expected result: ₹10,000

**Repair cost estimation**

```text
Estimate repair cost with 5000 rupees for parts and 3000 rupees for labor
```

Expected result: ₹8,000

**Maintenance report summary**

```text
Summarize this maintenance report: The conveyor motor overheated. The cooling fan was replaced and the motor returned to normal temperature.
```

**General question**

```text
What is an intelligent maintenance agent?
```

Expected behavior: Answer normally without executing a tool.

## Validation and Safety

- Tool arguments are validated using Pydantic schemas.
- Unexpected arguments are rejected.
- Negative cost and downtime values are rejected.
- Unknown tool names cannot execute.
- Only predefined Python functions can be executed.
- LLM-generated code is never executed.
- Execution decisions and results are recorded in JSON logs.

## Logging

Execution records are stored in:

`logs/execution_logs.json`

Each record includes:
- UTC timestamp
- User query
- Model decision
- Tool arguments
- Validation status
- Execution status
- Final structured response

## Limitations

- Tool selection relies on a small local LLM and lightweight intent guard.
- Natural-language intent detection may not handle every phrasing.
- The summary function extracts the first three sentences and does not perform advanced semantic summarization.
- Only one tool call is executed per request.

## Future Improvements

- Improve tool selection using a dedicated intent classifier.
- Support multiple tool calls in one request.
- Add richer maintenance report summarization.
- Add retry handling and stronger error recovery.
- Expand tool schemas and integration tests.
