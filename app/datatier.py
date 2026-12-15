"""
datatier.py

Thin wrapper around sqlite3 for running queries. Every function takes an
open connection, a SQL string and an optional list of parameters for the
? placeholders. Errors are printed and reported through the return value
instead of being raised, so callers never have to catch exceptions.
"""


def _execute(dbConn, sql, parameters):
    """Runs sql with optional parameters and returns the cursor."""
    cursor = dbConn.cursor()
    cursor.execute(sql, parameters if parameters is not None else ())
    return cursor


def select_one_row(dbConn, sql, parameters=None):
    """
    Returns the first row of a SELECT, () when it matches nothing,
    or None if the query fails.
    """
    try:
        row = _execute(dbConn, sql, parameters).fetchone()
    except Exception as error:
        print("select_one_row failed:", error)
        return None
    return row if row is not None else ()


def select_n_rows(dbConn, sql, parameters=None):
    """
    Returns every row of a SELECT as a list ([] when it matches nothing),
    or None if the query fails.
    """
    try:
        return _execute(dbConn, sql, parameters).fetchall()
    except Exception as error:
        print("select_n_rows failed:", error)
        return None


def perform_action(dbConn, sql, parameters=None):
    """
    Runs an INSERT, UPDATE or DELETE and commits it. Returns the number of
    rows changed (0 means nothing matched), or -1 if the query fails.
    """
    try:
        cursor = _execute(dbConn, sql, parameters)
        dbConn.commit()
    except Exception as error:
        print("perform_action failed:", error)
        return -1
    return cursor.rowcount
