"""
objecttier.py

Turns rows from the data tier into read-only Python objects and holds the
queries the application needs. Nothing here prints except the data tier's
own error messages.
"""
from dataclasses import dataclass

import datatier


# ---------------------------------------------------------------- objects

@dataclass(frozen=True)
class Lobbyist:
    """One search result: a lobbyist's ID, name and phone number."""
    Lobbyist_ID: int
    First_Name: str
    Last_Name: str
    Phone: str


@dataclass(frozen=True)
class LobbyistDetails:
    """Everything known about one lobbyist, plus years, employers and pay."""
    Lobbyist_ID: int
    Salutation: str
    First_Name: str
    Middle_Initial: str
    Last_Name: str
    Suffix: str
    Address_1: str
    Address_2: str
    City: str
    State_Initial: str
    Zip_Code: str
    Country: str
    Email: str
    Phone: str
    Fax: str
    Years_Registered: list
    Employers: list
    Total_Compensation: float


@dataclass(frozen=True)
class LobbyistClients:
    """A lobbyist's total pay for one year and the clients who paid it."""
    Lobbyist_ID: int
    First_Name: str
    Last_Name: str
    Phone: str
    Total_Compensation: float
    Clients: list


# ---------------------------------------------------------------- helpers

def _count(dbConn, table):
    """Number of rows in table, or -1 on error."""
    row = datatier.select_one_row(dbConn, f"SELECT COUNT(*) FROM {table}")
    return -1 if row is None else row[0]


def _column(dbConn, sql, parameters):
    """First column of every row a query returns ([] on error)."""
    rows = datatier.select_n_rows(dbConn, sql, parameters)
    return [row[0] for row in rows] if rows else []


def _lobbyist_exists(dbConn, lobbyist_id):
    row = datatier.select_one_row(
        dbConn, "SELECT Lobbyist_ID FROM LobbyistInfo WHERE Lobbyist_ID = ?",
        [lobbyist_id])
    return bool(row)


def _changed_one_or_more(result):
    """Maps a perform_action result to 1 (rows changed) or 0 (none / error)."""
    return 1 if result is not None and result > 0 else 0


# ---------------------------------------------------------------- statistics

def num_lobbyists(dbConn):
    """Number of lobbyists, or -1 on error."""
    return _count(dbConn, "LobbyistInfo")


def num_employers(dbConn):
    """Number of employers, or -1 on error."""
    return _count(dbConn, "EmployerInfo")


def num_clients(dbConn):
    """Number of clients, or -1 on error."""
    return _count(dbConn, "ClientInfo")


# ---------------------------------------------------------------- queries

def get_lobbyists(dbConn, pattern):
    """
    Lobbyists whose first or last name matches the SQL LIKE pattern
    (_ and % wildcards), ordered by ID. Returns [] if none match or on error.
    """
    sql = """SELECT Lobbyist_ID, First_Name, Last_Name, Phone
             FROM LobbyistInfo
             WHERE First_Name LIKE ? OR Last_Name LIKE ?
             ORDER BY Lobbyist_ID ASC"""
    rows = datatier.select_n_rows(dbConn, sql, [pattern, pattern]) or []
    return [Lobbyist(*row) for row in rows]


def get_lobbyist_details(dbConn, lobbyist_id):
    """
    A LobbyistDetails for the given ID, or None if there is no such
    lobbyist (or an error occurred).
    """
    sql = """SELECT Lobbyist_ID, Salutation, First_Name, Middle_Initial,
                    Last_Name, Suffix, Address_1, Address_2, City,
                    State_Initial, ZipCode, Country, Email, Phone, Fax
             FROM LobbyistInfo
             WHERE Lobbyist_ID = ?"""
    row = datatier.select_one_row(dbConn, sql, [lobbyist_id])
    if not row:
        return None

    years = _column(dbConn, """SELECT Year
                               FROM LobbyistYears
                               WHERE Lobbyist_ID = ?
                               ORDER BY Year ASC""", [lobbyist_id])

    employers = _column(dbConn, """SELECT DISTINCT Employer_Name
                                   FROM EmployerInfo
                                   WHERE Employer_ID IN (SELECT Employer_ID
                                                         FROM LobbyistAndEmployer
                                                         WHERE Lobbyist_ID = ?)
                                   ORDER BY Employer_Name ASC""", [lobbyist_id])

    total = datatier.select_one_row(
        dbConn,
        "SELECT SUM(Compensation_Amount) FROM Compensation WHERE Lobbyist_ID = ?",
        [lobbyist_id])
    total_compensation = total[0] if total and total[0] is not None else 0.0

    return LobbyistDetails(*row, years, employers, total_compensation)


def get_top_N_lobbyists(dbConn, N, year):
    """
    The N lobbyists paid the most in the given year, highest first, each
    with the clients that paid them that year. Returns [] if the year has
    no data or on error.
    """
    sql = """SELECT DISTINCT LobbyistInfo.Lobbyist_ID, First_Name, Last_Name, Phone,
                    SUM(Compensation_Amount) AS Total_Compensation
             FROM LobbyistInfo
             JOIN Compensation ON LobbyistInfo.Lobbyist_ID = Compensation.Lobbyist_ID
             WHERE strftime('%Y', Period_End) = ?
             GROUP BY LobbyistInfo.Lobbyist_ID
             ORDER BY Total_Compensation DESC
             LIMIT ?"""
    clients_sql = """SELECT ClientInfo.Client_Name
                     FROM ClientInfo
                     JOIN Compensation ON ClientInfo.Client_ID = Compensation.Client_ID
                     WHERE Compensation.Lobbyist_ID = ?
                       AND strftime('%Y', Compensation.Period_End) = ?
                     GROUP BY Compensation.Client_ID
                     ORDER BY ClientInfo.Client_Name ASC"""

    rows = datatier.select_n_rows(dbConn, sql, [str(year), N]) or []
    return [
        LobbyistClients(*row, _column(dbConn, clients_sql, [row[0], str(year)]))
        for row in rows
    ]


# ---------------------------------------------------------------- updates

def add_lobbyist_year(dbConn, lobbyist_id, year):
    """
    Registers the lobbyist for the given year. Returns 1 on success, 0 if
    the lobbyist does not exist or the insert fails.
    """
    if not _lobbyist_exists(dbConn, lobbyist_id):
        return 0
    return _changed_one_or_more(datatier.perform_action(
        dbConn, "INSERT INTO LobbyistYears (Lobbyist_ID, Year) VALUES (?, ?)",
        [lobbyist_id, year]))


def set_salutation(dbConn, lobbyist_id, salutation):
    """
    Replaces the lobbyist's salutation ("" clears it). Returns 1 on success,
    0 if the lobbyist does not exist or the update fails.
    """
    if not _lobbyist_exists(dbConn, lobbyist_id):
        return 0
    return _changed_one_or_more(datatier.perform_action(
        dbConn, "UPDATE LobbyistInfo SET Salutation = ? WHERE Lobbyist_ID = ?",
        [salutation, lobbyist_id]))
