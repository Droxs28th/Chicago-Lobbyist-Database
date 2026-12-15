# Chicago Lobbyist Database

A three-tier command-line application for querying and managing lobbyist 
registration data for the City of Chicago.

## Architecture
- **app/datatier.py** — low-level SQL execution layer (parameterized queries, 
  error handling)
- **app/objecttier.py** — business logic layer; builds Lobbyist, LobbyistDetails, 
  and LobbyistClients objects from raw query results
- **app/main.py** — CLI presentation layer

## Features
- Search lobbyists by first/last name (SQL wildcard support)
- View full lobbyist details: contact info, years registered, employers, 
  total compensation
- Rank top N lobbyists by compensation for a given year, with associated clients
- Register a new year for an existing lobbyist
- Update a lobbyist's salutation

## Tech
Python, SQLite3, parameterized queries (SQL injection prevention)

## Setup
Requires Python 3.7 or newer. No packages to install; `sqlite3` is part of the standard library.

```bash
cd app
python3 main.py
```

Run it from inside `app/`, because `main.py` opens `Chicago_Lobbyists.db` from the current folder.

## Data
`app/Chicago_Lobbyists.db` is a SQLite database of lobbyist registrations, employers, clients and compensation, from the City of Chicago's public lobbyist data.
