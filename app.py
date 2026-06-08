import os
import sqlite3
import pandas as pd
import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# --- Config ---
from dotenv import load_dotenv
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
DB_PATH = "data/company.db"

# --- Load DB schema ---
def get_schema():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    schema = ""
    for (table,) in tables:
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        cols = ", ".join([f"{col[1]} ({col[2]})" for col in columns])
        schema += f"Table: {table} | Columns: {cols}\n"
    conn.close()
    return schema

# --- Run SQL query ---
def run_query(sql):
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query(sql, conn)
        conn.close()
        return df, None
    except Exception as e:
        conn.close()
        return None, str(e)

# --- Generate SQL from natural language ---
def generate_sql(question, schema):
    llm = ChatGroq(api_key=GROQ_API_KEY, model="llama-3.3-70b-versatile")
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an expert SQL generator.
Given the database schema below, write a valid SQLite SQL query for the user's question.
Return ONLY the raw SQL query. No explanation, no markdown, no backticks.

Schema:
{schema}"""),
        ("human", "{question}")
    ])
    chain = prompt | llm
    response = chain.invoke({"schema": schema, "question": question})
    return response.content.strip()

# --- Streamlit UI ---
st.set_page_config(page_title="NL to SQL", page_icon="🗄️")
st.title("🗄️ NL-to-SQL Reporting Platform")
st.caption("Ask questions in plain English — get instant SQL results")

schema = get_schema()

with st.expander("📋 View Database Schema"):
    st.text(schema)

question = st.text_input("Ask a question about the data:", placeholder="e.g. Who are the top 3 employees by salary?")

if st.button("Run Query") and question:
    with st.spinner("Generating SQL..."):
        sql = generate_sql(question, schema)

    st.subheader("Generated SQL")
    st.code(sql, language="sql")

    with st.spinner("Running query..."):
        df, error = run_query(sql)

    if error:
        st.error(f"SQL Error: {error}")
    else:
        st.subheader("Results")
        st.dataframe(df)