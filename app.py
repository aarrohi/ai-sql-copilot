from openai import OpenAI

client = OpenAI()


def welcome_user():
    print("Welcome to AI SQL Copilot")
    print()


def choose_dialect():
    while True:
        print("Choose SQL dialect:")
        print("1. BigQuery")
        print("2. Snowflake")
        print("3. PostgreSQL")
        print()

        choice = input("Enter your choice: ")

        if choice == "1":
            return "BigQuery"
        elif choice == "2":
            return "Snowflake"
        elif choice == "3":
            return "PostgreSQL"
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
            print()


def get_business_question():
    question = input("Enter your analytics/business question: ")
    return question


def build_sql_prompt(question, dialect):
    return f"""
You are an Analytics Engineer.

Use {dialect} SQL.

Assume there is one table called events.

Columns:
- user_id
- event_timestamp
- country
- device
- event_name
- session_id
- revenue

Business Question:
{question}

Return your response in the following format:

1. SQL Query

2. Explanation

3. Assumptions
"""


def ask_gpt(prompt):
    response = client.responses.create(
        model="gpt-5.5",
        input=prompt
    )

    return response.output_text


def show_response(response):
    print()
    print("==============================")
    print("AI SQL Copilot Response")
    print("==============================")
    print()
    print(response)


def main():
    welcome_user()

    dialect = choose_dialect()

    question = get_business_question()

    prompt = build_sql_prompt(question, dialect)

    response = ask_gpt(prompt)

    show_response(response)


main()