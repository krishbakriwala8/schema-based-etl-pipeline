import csv
import json
from typing import List, Dict, Any

# ========================
# SCHEMA DEFINITION
# ========================
USER_SCHEMA = {
    "user_id": {"type": int, "required": True, "unique": True},
    "name": {"type": str, "required": True},
    "age": {"type": int, "required": False, "min": 0, "max": 120},
    "email": {"type": str, "required": True, "pattern": r"^[^@]+@[^@]+\.[^@]+$"},
    "signup_date": {"type": str, "required": False}
}

def validate_record(record: Dict[str, Any], schema: Dict) -> List[str]:
    
    errors = []
    for field, rules in schema.items():
        value = record.get(field)
        expected_type = rules["type"]
        required = rules.get("required", False)

        # Handle missing values
        if value is None or value == "":
            if required:
                errors.append(f"Missing required field: {field}")
            continue

        # Type conversion attempt (for int, float, etc.)
        if expected_type == int:
            try:
                int(value)
            except (ValueError, TypeError):
                errors.append(f"Field '{field}' must be an integer, got '{value}'")
        elif expected_type == float:
            try:
                float(value)
            except (ValueError, TypeError):
                errors.append(f"Field '{field}' must be a float, got '{value}'")
        elif expected_type == str:
            if not isinstance(value, str):
                errors.append(f"Field '{field}' must be a string, got {type(value).__name__}")
        # Add other types as needed

        # Additional constraints (e.g., min/max for age)
        if field == "age" and value:
            try:
                age_val = int(value)
                if age_val < rules.get("min", 0) or age_val > rules.get("max", 120):
                    errors.append(f"Field 'age' must be between {rules['min']} and {rules['max']}")
            except:
                pass  # already caught above

        # Email pattern check (simple)
        if field == "email" and value and "@" not in value:
            errors.append(f"Field 'email' does not contain '@'")

    return errors

# ========================
# INGESTION (raw strings only)
# ========================
def ingest_csv(file_path: str) -> List[Dict[str, Any]]:
    
    records = []
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            # Keep all values as strings; empty strings become None for consistency
            record = {key: (value if value != "" else None) for key, value in row.items()}
            records.append(record)
    return records

# ==============
# PREPROCESSING 
# ==============
def preprocess_record(record: Dict[str, Any]) -> Dict[str, Any]:
    
    cleaned = record.copy()

    # Trim strings
    for field in ["name", "email", "signup_date"]:
        if cleaned.get(field) and isinstance(cleaned[field], str):
            cleaned[field] = cleaned[field].strip()

    # Convert to proper types (safe because validation passed)
    if cleaned.get("user_id"):
        cleaned["user_id"] = int(cleaned["user_id"])
    if cleaned.get("age"):
        cleaned["age"] = int(cleaned["age"])

    # Standardize email
    if cleaned.get("email"):
        cleaned["email"] = cleaned["email"].lower()

    return cleaned

# ========================
# ETL PIPELINE
# ========================
def run_etl(file_path: str, schema: Dict) -> List[Dict[str, Any]]:
    print("=== Starting ETL Pipeline ===")

    # Step 1: Ingest raw data (all strings)
    print("Ingesting data...")
    raw_records = ingest_csv(file_path)
    print(f"Ingested {len(raw_records)} raw records.")

    # Step 2: Validate against schema
    valid_records = []
    for i, record in enumerate(raw_records):
        errors = validate_record(record, schema)
        if errors:
            print(f"Record {i} skipped due to validation errors: {errors}")
            continue

        # Step 3: Preprocess (convert types, clean)
        cleaned = preprocess_record(record)
        valid_records.append(cleaned)

    print(f"Valid records after preprocessing: {len(valid_records)}")
    return valid_records

# ========================
# OUTPUT
# ========================
def save_cleaned_data(records: List[Dict[str, Any]], output_path: str):
    with open(output_path, 'w') as f:
        json.dump(records, f, indent=2)
    print(f"Saved {len(records)} cleaned records to {output_path}")

# ========================
# EXAMPLE USAGE
# ========================
if __name__ == "__main__":
    # Replace with your actual CSV file path
    cleaned = run_etl("users.csv", USER_SCHEMA)
    save_cleaned_data(cleaned, "cleaned_users.json")
    print("\nFinal cleaned records:")
    for rec in cleaned:
        print(rec)