# OpsFlo AI Developer Intern – Technical Assessment

## Task 1: Intelligent Maintenance Agent

### Architecture Diagram

```mermaid
flowchart TD
    A[User enters maintenance complaint] --> B[Input Validation]
    B -->|Valid complaint| C[Prompt Builder]
    B -->|Empty complaint| X[Reject Input]
    C --> D[Ollama Local LLM - Llama 3.2 3B]
    D --> E[Structured JSON Classification]
    E --> F[Pydantic Schema Validation]
    F -->|Valid output| G[Display Classification]
    F -->|Invalid output| H[Validation Error]
    G --> I[SQLite Database]
    I --> J[Display Database Record ID]
```

### Component Responsibilities

- **main.py:** Accepts user input and coordinates the classification workflow.
- **prompt.py:** Provides instructions and classification rules to the LLM.
- **classifier.py:** Calls Ollama and processes the model response.
- **models.py:** Validates structured output using Pydantic.
- **database.py:** Creates the SQLite database and stores complaint records.

### Data Flow

1. The user enters a maintenance complaint.
2. Input validation rejects empty complaints.
3. The application sends the complaint and classification instructions to Ollama.
4. The local LLM generates a category, priority, and explanation.
5. Pydantic validates the generated structure.
6. The validated result is displayed.
7. The complaint and classification are stored in SQLite.

---

## Task 5: Structured Tool Calling & Function Execution

### Architecture Diagram

```mermaid
flowchart TD
    A[User enters natural language request] --> B[Main Application]
    B --> C[LLM Handler]
    C --> D[Ollama Local LLM]
    D --> E{Tool call required?}
    E -->|No| F[Generate Direct Response]
    E -->|Yes| G[Extract Tool Name and Arguments]
    G --> H[Schema Validation - Pydantic]
    H -->|Invalid| I[Reject Tool Arguments]
    H -->|Valid| J[Allowlisted Tool Executor]
    J --> K[Trusted Python Functions]
    K --> L[Structured Tool Result]
    L --> M[LLM Generates Final Response]
    F --> N[Execution Logger]
    I --> N
    M --> N
    N --> O[Display Final Response]
```

### Component Responsibilities

- **main.py:** Coordinates user input, LLM tool selection, execution, and final response.
- **llm_handler.py:** Sends requests to Ollama and handles model tool-call responses.
- **schemas.py:** Defines tool schemas and validates tool arguments.
- **functions.py:** Contains trusted Python functions for calculations and summarization.
- **executor.py:** Validates tool requests and executes only registered functions.
- **logger.py:** Records model decisions, arguments, validation status, execution results, and final responses.

### Data Flow

1. The user submits a request in natural language.
2. The LLM determines whether a registered tool is required.
3. If no tool is required, the application returns a direct response.
4. If a tool is required, the application extracts its name and arguments.
5. The arguments are validated against the defined schema.
6. The allowlisted executor invokes the corresponding trusted Python function.
7. The function returns a structured result.
8. The LLM uses the result to generate a final response.
9. The application logs the execution details and displays the final response.

---

## Design Considerations

- Local Ollama execution avoids dependence on paid hosted LLM APIs.
- Pydantic validation provides a structured boundary between model output and application logic.
- Task 5 uses an allowlisted function registry rather than executing arbitrary model-generated code.
- SQLite provides persistent storage for Task 1 classification records.
- Both applications are prototypes and would require further reliability, security, monitoring, and scalability improvements before production deployment.
