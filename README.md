# AI SQL Copilot

## Overview

AI SQL Copilot is a Python application that converts business questions into SQL using the OpenAI API.

The user selects a SQL dialect, enters an analytics question, and receives a SQL query along with an explanation and the assumptions used to generate it.

I built this project to better understand how large language models can assist Analytics Engineers with day-to-day SQL development while improving my Python and API integration skills.

---

## Features

- Generate SQL from business questions
- Support BigQuery, Snowflake, and PostgreSQL
- Explain the generated SQL
- List assumptions used to create the query
- Validate SQL dialect selection

---

## Tech Stack

- Python
- OpenAI API
- OpenAI GPT-5.5
- VS Code

---

## Project Structure

```text
ai-sql-copilot/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env.example
```

---

## How It Works

1. Select a SQL dialect.
2. Enter an analytics or business question.
3. The application builds a prompt for GPT.
4. GPT generates a SQL query, explains the logic, and lists any assumptions.
5. The response is displayed in the terminal.

---

## Running the Application

Install the required package.

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your OpenAI API key.

```text
OPENAI_API_KEY=your_api_key_here
```

Run the application.

```bash
python3 app.py
```

---

## Future Improvements

- Allow users to provide their own database schema
- Support multiple tables and joins
- Suggest SQL optimizations
- Generate dbt models from SQL
- Build a web interface

---

## Skills Demonstrated

- Python programming
- OpenAI API integration
- Prompt engineering
- SQL generation
- Function design
- User input validation