# Chicago Lobbyist Database

A three-tier command-line application for querying and managing lobbyist 
registration data for the City of Chicago.

## Architecture
- **datatier.py** — low-level SQL execution layer (parameterized queries, 
  error handling)
- **objecttier.py** — business logic layer; builds Lobbyist, LobbyistDetails, 
  and LobbyistClients objects from raw query results
- **main.py** — CLI presentation layer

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
