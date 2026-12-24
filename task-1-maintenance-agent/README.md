# OpsFlo AI Developer Intern – Technical Assessment

## Task 1: Intelligent Maintenance Agent (Agentic AI + SQL)

### Overview

This project implements an AI-powered industrial maintenance complaint classification system.

The application accepts maintenance complaints in natural language, analyzes them using a locally hosted Large Language Model (LLM), generates structured JSON output, validates the response using Pydantic, and stores the classification results in an SQLite database.

The application uses Ollama to run the AI model locally, avoiding paid OpenAI API calls.

### Features

- Natural language maintenance complaint input
- AI-based maintenance issue classification
- Four supported categories:
  - Electrical
  - Mechanical
  - Sensor
  - Unknown
- Three priority levels:
  - Low
  - Medium
  - High
- Structured JSON response generation
- Pydantic schema validation
- SQLite database persistence
- Automatic database and table creation
- Modular Python project structure
- Local AI execution using Ollama

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Ollama | Local LLM execution |
| Llama 3.2 3B | Maintenance complaint analysis |
| Pydantic | Structured output validation |
| SQLite | Persistent data storage |
| JSON | Structured classification results |

### Project Structure

```text
opsflo-ai-assignment/
│
├── task-1-maintenance-agent/
│   ├── main.py
│   ├── classifier.py
│   ├── database.py
│   ├── prompt.py
│   ├── models.py
│   └── database/
│       └── maintenance.db
│
├── task-5-tool-calling/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

### Setup Instructions

#### 1. Install Python

Install Python 3.10 or later and ensure Python is available in the system PATH.

#### 2. Install Ollama

Download and install Ollama for Windows:

https://ollama.com/download/windows

Verify the installation:

```powershell
ollama --version
```

#### 3. Download the Local AI Model

```powershell
ollama pull llama3.2:3b
```

#### 4. Install Python Dependencies

From the project root directory:

```powershell
pip install -r requirements.txt
```

Ensure the Ollama Python package is included in the requirements:

```text
ollama
pydantic
python-dotenv
```

#### 5. Run the Application

```powershell
python task-1-maintenance-agent/main.py
```

Enter a maintenance complaint when prompted.

### Application Workflow

1. The user enters a maintenance complaint.
2. The application validates that the complaint is not empty.
3. The complaint and system instructions are sent to the local Ollama model.
4. The model classifies the complaint into a category and priority.
5. The model generates a structured JSON response.
6. Pydantic validates the response against the defined schema.
7. The validated result is displayed to the user.
8. The result is inserted into the SQLite database.
9. The application displays the generated database record ID.

### Classification Rules

#### Category

| Category | Description |
|---|---|
| Electrical | Electrical wiring, motors, power supply, circuits, or electrical faults |
| Mechanical | Moving parts, conveyor belts, bearings, vibration, or mechanical failures |
| Sensor | Sensors, measurement devices, or incorrect or missing sensor readings |
| Unknown | Insufficient information to identify the issue |

#### Priority

| Priority | Description |
|---|---|
| High | Equipment stoppage, safety hazards, serious overheating, burning smell, or major production interruption |
| Medium | Reduced efficiency or noticeable malfunction |
| Low | Minor noise, small irregularities, or non-critical maintenance requirements |

### Sample Test Cases

#### Test Case 1: High Priority Electrical Issue

Input:

```text
The motor is overheating and producing a burning smell. The machine has stopped.
```

Expected classification:

```json
{
    "category": "Electrical",
    "priority": "High"
}
```

Observed result: Electrical, High.

#### Test Case 2: Medium Priority Mechanical Issue

Input:

```text
The conveyor belt is making unusual noise and vibrating during operation.
```

Expected classification:

```json
{
    "category": "Mechanical",
    "priority": "Medium"
}
```

Observed result: Mechanical, Medium.

#### Test Case 3: Empty Complaint

Input:

```text

```

Expected behavior:

The application should reject empty input without sending it to the AI model.

#### Test Case 4: Sensor Issue

Input:

```text
The temperature sensor is giving incorrect readings.
```

Expected classification:

```json
{
    "category": "Sensor",
    "priority": "Medium"
}
```

Note: The actual model result may vary and should be verified during testing.

#### Test Case 5: Unclear Complaint

Input:

```text
Something is wrong with the equipment.
```

Expected classification:

```json
{
    "category": "Unknown",
    "priority": "Medium"
}
```

Note: This is an expected behavior for testing, not a guaranteed model output. The result should be checked against the configured rules.

### Database Design

Database: SQLite

Table: `maintenance_complaints`

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key, auto-increment |
| complaint | TEXT | Original complaint |
| category | TEXT | Classified issue category |
| priority | TEXT | Assigned priority |
| explanation | TEXT | AI-generated explanation |
| created_at | DATETIME | Record creation timestamp |

The database is created automatically when the application runs.

### Assumptions

- Maintenance complaints are provided as natural language text.
- The model selects one category from the supported category list.
- The model selects one priority from the supported priority list.
- The AI-generated explanation is based on the complaint and configured classification rules.
- The local model may occasionally produce an incorrect classification.
- The application is a prototype and is not intended to replace professional maintenance or safety assessments.

### Trade-offs

- Local AI execution avoids API charges and sends complaint data to a locally running model.
- A smaller model requires fewer computing resources but may have lower classification accuracy than larger models.
- SQLite is simple and suitable for a prototype but is not designed for large-scale multi-user production workloads.
- AI-generated explanations are flexible but may not always be deterministic.

### Potential Production Improvements

- Add deterministic rule-based safety overrides for critical conditions.
- Introduce human review for high-risk maintenance decisions.
- Add confidence scores and classification audit logs.
- Implement a REST API using FastAPI.
- Add a dashboard for maintenance records and trends.
- Support multiple users and role-based access control.
- Use PostgreSQL for a production database.
- Add automated unit and integration testing.
- Improve exception handling, monitoring, and logging.
- Evaluate classification accuracy using a labeled maintenance dataset.

### Current Testing Status

| Feature | Status |
|---|---|
| Local Ollama model execution | PASS |
| AI classification | PASS |
| Structured JSON response | PASS |
| Pydantic validation | PASS |
| SQLite database creation | PASS |
| Complaint persistence | PASS |
| Multiple complaint records | PASS |
| OpenAI API dependency | Removed from Task 1 classifier |

### Author

OpsFlo AI Developer Intern Technical Assessment

