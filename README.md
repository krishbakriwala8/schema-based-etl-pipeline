# Schema-Based ETL Pipeline

A lightweight, modular ETL (Extract, Transform, Load) pipeline that enforces **schema-based validation** and **preprocessing** on CSV data. Designed for learning, prototyping, and as a foundation for scalable data workflows.

---

## 📖 Description

This project demonstrates a clean ETL architecture where data is:
- **Extracted** from a CSV file (as raw strings)
- **Validated** against a predefined schema (types, constraints, required fields)
- **Transformed** (cleaned, type-converted, standardized)
- **Loaded** into a JSON file for downstream use

Invalid records are automatically detected and skipped with clear error messages, ensuring only high-quality data proceeds.

---

## ✨ Features

- ✅ **Schema enforcement** – Define field types, required flags, and custom rules
- ✅ **Graceful error handling** – Continues processing even with invalid records
- ✅ **Modular functions** – Easy to extend or swap components
- ✅ **Self‑contained** – Uses only Python standard library (no external dependencies)
- ✅ **Well‑documented** – Clear docstrings and comments for learning

---

## 🛠️ Technologies

- Python 3.6+
- CSV, JSON modules

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/krishbakriwala8/schema-based-etl-pipeline.git
   cd schema-based-etl-pipeline
   ```

2. **Ensure Python 3.6+ is installed**  
   Check with `python --version`.

No additional packages are required.

---

## 🚀 Usage

### 1. Prepare your CSV file
Create a CSV file (e.g., `users.csv`) with headers matching your schema. Example:

```csv
user_id,name,age,email,signup_date
1,Alice,30,alice@example.com,2023-01-15
2,Bob,25,bob@example.com,2023-02-20
3,Charlie,invalid_age,charlie@example.com,2023-03-10
```

### 2. Run the ETL pipeline
Execute the script:
```bash
python etl_pipeline.py
```

The pipeline will:
- Read `users.csv` (or your specified file)
- Validate each row against `USER_SCHEMA`
- Print validation errors for skipped rows
- Save cleaned records to `cleaned_users.json`

### 3. Customize the schema
Edit the `USER_SCHEMA` dictionary in the script to match your own dataset. You can add new fields, change types, or add validation rules.

---

## 📁 Code Structure

| File              | Purpose                                                                 |
|-------------------|-------------------------------------------------------------------------|
| `etl_pipeline.py` | Main script containing all ETL functions and the execution flow.       |
| `users.csv`       | Example input file (you provide your own).                              |
| `cleaned_users.json` | Output file with valid, transformed records (generated after run).   |

**Key functions:**
- `ingest_csv()` – reads CSV into list of dictionaries (all values as strings)
- `validate_record()` – checks a record against the schema, returns error list
- `preprocess_record()` – cleans and converts types for valid records
- `run_etl()` – orchestrates the full pipeline
- `save_cleaned_data()` – writes results to JSON

---

## 📋 Example

### Input (`users.csv`)
```
user_id,name,age,email,signup_date
1,Alice,30,alice@example.com,2023-01-15
2,Bob,25,bob@example.com,2023-02-20
3,Charlie,invalid_age,charlie@example.com,2023-03-10
```

### Output (terminal)
```
=== Starting ETL Pipeline ===
Ingesting data...
Ingested 3 raw records.
Record 2 skipped due to validation errors: ["Field 'age' must be an integer, got 'invalid_age'"]
Valid records after preprocessing: 2
Saved 2 cleaned records to cleaned_users.json
```

### Output (`cleaned_users.json`)
```json
[
  {
    "user_id": 1,
    "name": "Alice",
    "age": 30,
    "email": "alice@example.com",
    "signup_date": "2023-01-15"
  },
  {
    "user_id": 2,
    "name": "Bob",
    "age": 25,
    "email": "bob@example.com",
    "signup_date": "2023-02-20"
  }
]
```

---

## 🧠 How It Works (Brief)

1. **Ingestion** – Reads CSV rows as strings, preserving raw data.
2. **Validation** – For each record, attempts type conversion and checks rules; errors are collected and logged.
3. **Preprocessing** – Only valid records proceed: strings are trimmed, emails lowercased, and types converted.
4. **Load** – Cleaned records are saved as JSON.

This separation ensures that the pipeline is robust and easy to debug.

---

## 📈 Scaling to Big Data

The concepts in this script directly translate to distributed frameworks like **Apache Spark** or **Dask**:
- **Schema enforcement** becomes Spark DataFrame schemas.
- **Validation** can be done with UDFs or built-in functions.
- **Preprocessing** is applied in transformations.
- **Loading** can write to Parquet/ORC instead of JSON.

This code serves as a **learning foundation** for those concepts.

---

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests for:
- Additional data sources (APIs, databases)
- More complex validation rules
- Performance improvements
- Unit tests

---

## 🙌 Acknowledgments

Inspired by real-world ETL challenges and the need for clean, documented data pipelines.

