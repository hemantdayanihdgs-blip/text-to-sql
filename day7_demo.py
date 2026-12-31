import sqlite3
from db import get_readonly_connection
from parameterized_retrieval import generate_sql


def display_results(columns, rows):
    if not rows:
        print("No results found.")
        return

    widths = [
        max(len(str(columns[index])), max(len(str(row[index])) for row in rows))
        for index in range(len(columns))
    ]

    print(" | ".join(
        f"{columns[index]:<{widths[index]}}"
        for index in range(len(columns))
    ))
    print("-+-".join("-" * width for width in widths))

    for row in rows:
        print(" | ".join(
            f"{str(row[index]):<{widths[index]}}"
            for index in range(len(columns))
        ))


def main():
    question = input("Enter your question: ").strip()

    if not question:
        print("Please enter a question.")
        return

    generated = generate_sql(question)

    if generated is None:
        print("Sorry, I cannot safely answer that question with the current SQL generator.")
        return

    sql, parameters = generated

    print("\nGenerated SQL:")
    print(sql)

    if parameters:
        print("Parameters:", parameters)

    connection = get_readonly_connection()

    try:
        cursor = connection.execute(sql, parameters)

        if cursor.description is None:
            raise ValueError("Query did not return a result set.")

        columns = [description[0] for description in cursor.description]
        rows = cursor.fetchall()

        print("\nQuery Results:\n")
        display_results(columns, rows)

    except (sqlite3.Error, ValueError) as error:
        print("Execution error:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    main()
