from collections import Counter
import math
import sqlite3
from db import authorize

def normalize_value(value):
    if isinstance(value, float):
        if math.isnan(value):
            return ("float", "nan")
        if math.isinf(value):
            return ("float", "inf" if value > 0 else "-inf")
        return ("float", round(value, 8))
    if isinstance(value, bytes):
        return ("bytes", value.hex())
    return value

def fetch_query_result(connection, sql):
    connection.set_authorizer(authorize)
    cursor = connection.cursor()
    cursor.execute(sql)
    if cursor.description is None:
        raise ValueError("SQL must return a result set.")
    columns = tuple(description[0] for description in cursor.description)
    rows = [tuple(normalize_value(value) for value in row) for row in cursor.fetchall()]
    return columns, rows

def compare_query_results(connection, candidate_sql, reference_sql, order_sensitive=False):
    candidate_columns, candidate_rows = fetch_query_result(connection, candidate_sql)
    reference_columns, reference_rows = fetch_query_result(connection, reference_sql)

    if len(candidate_columns) != len(reference_columns):
        return {
            "match": False,
            "reason": "Column count differs.",
            "candidate_columns": candidate_columns,
            "reference_columns": reference_columns
        }

    if not candidate_rows and not reference_rows:
        return {
            "match": False,
            "reason": "Both queries returned no rows; equivalence cannot be established from this database.",
            "candidate_columns": candidate_columns,
            "reference_columns": reference_columns,
            "candidate_row_count": 0,
            "reference_row_count": 0,
            "order_sensitive": order_sensitive
        }

    rows_match = candidate_rows == reference_rows if order_sensitive else Counter(candidate_rows) == Counter(reference_rows)

    return {
        "match": rows_match,
        "reason": "Results match." if rows_match else "Result rows differ.",
        "candidate_columns": candidate_columns,
        "reference_columns": reference_columns,
        "candidate_row_count": len(candidate_rows),
        "reference_row_count": len(reference_rows),
        "order_sensitive": order_sensitive
    }

def score_query(connection, candidate_sql, reference_sql, order_sensitive=False):
    try:
        return compare_query_results(connection, candidate_sql, reference_sql, order_sensitive)
    except (sqlite3.Error, ValueError) as error:
        return {
            "match": False,
            "reason": "Query execution or result validation failed.",
            "error": str(error)
        }
