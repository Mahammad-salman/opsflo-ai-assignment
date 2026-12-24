# Assumptions

This document describes the assumptions made while implementing Task 1 – Intelligent Maintenance Agent and Task 5 – Structured Tool Calling & Function Execution.

## Task 1 – Intelligent Maintenance Agent

1. Maintenance complaints are provided as natural-language text by the user.
2. Complaint classification is restricted to four predefined categories: Electrical, Mechanical, Sensor, and Unknown.
3. Priority assignment is based on the reported severity and potential production impact described in the complaint.
4. The LLM is used to interpret the complaint and generate structured classification information.
5. The generated output must follow the defined data structure and pass Pydantic validation before it is processed.
6. SQLite is sufficient for storing maintenance complaint records in this local demonstration.
7. The system depends on the locally installed Ollama model being available during execution.
8. The classification and priority results may vary depending on the wording of the complaint and the LLM's interpretation.

## Task 5 – Structured Tool Calling & Function Execution

1. The LLM is responsible for identifying the user's intent and selecting an appropriate predefined function.
2. The application provides three predefined functions: calculate downtime, estimate repair cost, and generate a maintenance summary.
3. Python functions perform the actual calculations and summary generation; the LLM does not execute generated Python code.
4. Tool arguments must match the defined schema and pass validation before execution.
5. Missing arguments, invalid values, and unknown function names must be rejected or handled through controlled error responses.
6. Unrelated user questions should not trigger unnecessary tool execution.
7. The tool-calling workflow uses a locally installed Ollama model and assumes the model is available during execution.
8. Function results are treated as the authoritative calculation output, while the LLM may generate a natural-language explanation for the user.
9. Execution logs are maintained to record model decisions, arguments, validation, execution status, and final responses.

## Scope

These assumptions apply to the current technical assessment demonstration. They do not represent all requirements of a production industrial maintenance system.