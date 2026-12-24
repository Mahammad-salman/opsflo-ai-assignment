
import json

from classifier import classify_complaint
from database import initialize_database, save_complaint


def main():
    # Create the database table before processing complaints
    initialize_database()

    print("=" * 50)
    print(" OPSFLO - INTELLIGENT MAINTENANCE AGENT")
    print("=" * 50)

    # Accept a maintenance complaint from the user
    complaint = input("\nEnter maintenance complaint: ").strip()

    # Reject empty input
    if not complaint:
        print("Error: Complaint cannot be empty.")
        return

    try:
        # Send complaint to the AI classifier
        result = classify_complaint(complaint)

        # Convert validated Pydantic result into a dictionary
        result_data = result.model_dump()

        # Convert the result into formatted JSON
        json_output = json.dumps(result_data, indent=4)

        # Display the structured JSON result
        print("\nAI Classification Result:")
        print(json_output)

        # Save the validated result in the SQL database
        record_id = save_complaint(result)

        print(f"\nComplaint successfully stored in SQLite.")
        print(f"Database Record ID: {record_id}")

    except Exception as error:
        print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()
