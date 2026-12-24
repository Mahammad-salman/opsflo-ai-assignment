# Trade-offs

This document explains the technology choices and implementation approaches used in Task 1 – Intelligent Maintenance Agent and Task 5 – Structured Tool Calling & Function Execution.

## Task 1 – Intelligent Maintenance Agent

| Decision | Alternative | Reason for Selection |
|---|---|---|
| Ollama for local LLM execution | Hosted LLM API | Allows local model execution without depending on an external API service or API key. |
| Llama 3.2 (3B) | Larger LLM models | A smaller model is easier to run locally and sufficient for a demonstration of complaint classification. |
| SQLite | PostgreSQL or MySQL | SQLite provides lightweight local database storage without requiring a separate database server. |
| Pydantic validation | Manual validation using conditional statements | Pydantic provides structured validation of generated fields and helps reject invalid outputs. |
| Modular Python files | Single large Python file | Separating classification, prompts, models, and database logic improves readability and maintainability. |
| unittest | External testing frameworks | Python's built-in unittest framework is sufficient for the project's automated tests without adding another dependency. |

## Task 5 – Structured Tool Calling & Function Execution

| Decision | Alternative | Reason for Selection |
|---|---|---|
| LLM-based tool selection | Fully rule-based intent detection | Allows natural-language requests to be mapped to predefined functions using model reasoning. |
| Predefined Python functions | LLM-generated executable code | Restricting execution to trusted functions improves safety and predictability. |
| Pydantic argument validation | Direct execution of model-generated arguments | Validation helps reject missing, invalid, negative, or unexpected arguments before execution. |
| Allowlisted tool registry | Dynamic function execution | Only explicitly registered functions can be executed, reducing the risk of unintended operations. |
| Ollama with Llama 3.2 (3B) | Hosted LLM API or larger model | Supports local experimentation and avoids external API dependency for this demonstration. |
| JSON execution logging | Console-only output | Structured logs preserve model decisions, arguments, execution status, and final responses for debugging and traceability. |
| Deterministic Python calculations | Asking the LLM to calculate directly | Python functions provide consistent calculation results and reduce arithmetic errors. |

## Overall Design Considerations

The project prioritizes local execution, simplicity, validation, safety, and clear separation of responsibilities.

These choices make the applications suitable for a technical assessment and local demonstration. A production system would require additional considerations such as scalability, authentication, monitoring, and operational reliability.