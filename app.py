from dotenv import load_dotenv
load_dotenv() #loads all the environment variables

import streamlit as st
import os
import sqlite3

import google.generativeai as genai

##Configure our API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#Function to load Google gemini model and provide SQL query as a response
def get_gemini_response(question,prompt):
    model=genai.GenerativeModel("gemini-3.5-flash-lite")
    print(type(prompt), type(question))
    print(repr(prompt)[:100], repr(question)[:100])
    response=model.generate_content([prompt,question])
    return response.text

# Functon to retrieve query from the sql database
def read_sql_query(sql,db):
    conn=sqlite3.connect(db)
    cur=conn.cursor()
    cur.execute(sql)
    rows=cur.fetchall()
    conn.commit()
    conn.close()
    for row in rows:
        print(row)
    return rows 


## Defining the prompt
prompt="""
    You are an expert in converting English questions to SQL query! 
    The SQL database has the employee and has two tables employees 
    and departments and has the following columns - departments table
    has columns like - dept_id, dept_name , employees table has columns
    like - emp_id, name,dept_id, salary,hire_date
    \n\n For eg, Example 1: Show every employee with their department name?
    SELECT e.emp_id, e.name, d.dept_name, e.salary FROM employees e JOIN 
    departments d ON e.dept_id = d.dept_id; Example 2: What is the average 
    salary of all employees? SELECT AVG(salary) AS avg_salary FROM employees;
    Example 3: What is the average salary in each department? SELECT d.dept_name,
    AVG(e.salary) AS avg_salary FROM employees e JOIN departments d ON e.dept_id = d.dept_id GROUP BY d.dept_name; Example 4: How many employees are in each department, including departments with none? SELECT d.dept_name, COUNT(e.emp_id) AS employee_count FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id GROUP BY d.dept_name; Example 5: Who is the highest-paid employee? SELECT name, salary FROM employees WHERE salary = (SELECT MAX(salary) FROM employees); Example 6: Which employees earn more than the company average? SELECT name, salary FROM employees WHERE salary > (SELECT AVG(salary) FROM employees); Example 7: Who is the highest-paid employee in each department? SELECT d.dept_name, e.name, e.salary FROM employees e JOIN departments d ON e.dept_id = d.dept_id WHERE e.salary = (SELECT MAX(salary) FROM employees WHERE dept_id = e.dept_id); Example 8: Which departments have an average salary above the company average? SELECT d.dept_name, AVG(e.salary) AS avg_salary FROM employees e JOIN departments d ON e.dept_id = d.dept_id GROUP BY d.dept_name HAVING AVG(e.salary) > (SELECT AVG(salary) FROM employees); Example 9: Which employees were hired on or after 2023-01-01, newest first, with their department? SELECT e.name, d.dept_name, e.hire_date FROM employees e JOIN departments d ON e.dept_id = d.dept_id WHERE e.hire_date >= '2023-01-01' ORDER BY e.hire_date DESC; Example 10: Which employees earn more than the average of their own department? SELECT e.name, e.salary, d.dept_name FROM employees e JOIN departments d ON e.dept_id = d.dept_id WHERE e.salary > (SELECT AVG(salary) FROM employees WHERE dept_id = e.dept_id); 
    Return ONLY the raw SQL query. Do not include any explanation, comments, or markdown formatting. Do not use ``` or the word sql.
    also the sql code should not have ''' in the beginning or end and sql word in the output
    """


## Streamlit App

st.set_page_config(page_title=" I can retrieve any SQL query")
st.header("Gemini App to retrieve SQL Data")

question=st.text_input("Input: ", key="input")

submit=st.button("Ask Question")

# if submit is clicked
if submit:
    response= get_gemini_response(question,prompt)
    print(response)
    data=read_sql_query(response,"employee.db")
    st.subheader(" The Response is:")
    for row in data:
        print(row)
        st.header(row)

