# Task 5 – Edge Case Examples



These examples document validation and execution behaviors covered by the automated unit tests.



## Case 1: Negative Downtime



Input arguments:



{

  "hours": -5,

  "cost_per_hour": 2000

}



Expected behavior:

- Pydantic validation rejects negative downtime.

- Tool execution is not performed.

- The request is rejected.



## Case 2: Unknown Tool



Tool name: delete_database



Expected behavior:

- The tool is not present in the allowlisted registry.

- The executor rejects the request.

- No arbitrary code is executed.



## Case 3: Missing Required Argument



Tool: calculate_downtime



Arguments:



{

  "hours": 5

}



Expected behavior:

- Schema validation detects the missing cost_per_hour argument.

- The request is rejected.

- The calculation function is not executed.



## Case 4: General Question – No Tool Required



Input: What is an intelligent maintenance agent?



Observed behavior:

- Model decision: no_tool_needed

- Validation status: not_required

- Execution status: not_executed

- The application returns a direct response without executing a Python tool.



## Automated Test Verification



The Task 5 automated test suite passed all 7 tests, including negative values, unknown tools, missing arguments, and empty summaries.


