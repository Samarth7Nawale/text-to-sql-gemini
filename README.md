# Text2SQL-Gemini

A Streamlit app that turns natural-language questions into SQL queries using Google Gemini, runs them on a local SQLite database, and shows the results.

Example: type *"What is the average salary of all employees?"* and the app generates and runs `SELECT AVG(salary) AS avg_salary FROM employees;`

## Features

- Converts English questions into SQL using a Gemini model
- Supports JOINs, subqueries, GROUP BY, HAVING and aggregate functions
- Runs the generated query on a SQLite database and displays the results
- Simple Streamlit interface

## Tech Stack

- Python 3.10+
- Streamlit
- Google Gemini API (`google-generativeai`)
- SQLite (`sqlite3`)
- python-dotenv

## Project Structure

```
LLM-SQL-RAG/
├── app.py              # Streamlit app (question -> SQL -> results)
├── sql.py              # Creates and fills the employee database
├── requirements.txt    # Python dependencies
├── .env.example        # Shows the environment variable needed
├── .gitignore
└── README.md
```

## Database Schema

**departments**

| Column    | Type        |
|-----------|-------------|
| dept_id   | INT (PK)    |
| dept_name | VARCHAR(50) |

**employees**

| Column    | Type          |
|-----------|---------------|
| emp_id    | INT (PK)      |
| name      | VARCHAR(50)   |
| dept_id   | INT (FK)      |
| salary    | DECIMAL(10,2) |
| hire_date | DATE          |

## Setup

1. **Clone the repository**
   ```
   git clone https://github.com/Samarth7Nawale/text-to-sql-gemini.git
   cd text-to-sql-gemini
   ```

2. **Create and activate a virtual environment**
   ```
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```
   pip install -r requirements.txt
   ```

4. **Add your Gemini API key**
   Get a key from [Google AI Studio](https://aistudio.google.com/), then create a file named `.env` in the project folder:
   ```
   GOOGLE_API_KEY=your_key_here
   ```
   Never commit this file or share your key.

5. **Create the database** (run once)
   ```
   python sql.py
   ```
   This creates `employee.db` with sample departments and employees.

6. **Run the app**
   ```
   streamlit run app.py
   ```

## Example Questions

- Show every employee with their department name
- What is the average salary in each department?
- How many employees are in each department?
- Who is the highest-paid employee?
- Which employees earn more than the company average?
- Who is the highest-paid employee in each department?
- Which departments have an average salary above the company average?
- Which employees were hired on or after 2023-01-01?
- Which employees earn more than the average of their own department?

## How It Works

1. The user types a question in the Streamlit app.
2. The question and a prompt (schema plus example queries) are sent to Gemini.
3. Gemini returns a SQL query.
4. The query runs on `employee.db` through SQLite.
5. The rows are shown in the app.

## Notes

- The model is configured in `app.py`. If you get a "model not found" error, list the models your key can use and update the name.
- Generated SQL is executed directly on the database. Keep this to local or demo data, and consider allowing only `SELECT` queries before using real data.

## Future Improvements

- Show results as a table with column headers
- Allow only read-only (`SELECT`) queries
- Add a retrieval step (RAG) for larger or more complex schemas
- Support more databases (MySQL, PostgreSQL)

## Author
Samarth Nawale