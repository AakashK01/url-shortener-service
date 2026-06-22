# TinyURL CLI

A command-line URL shortener backed by PostgreSQL. Enter a long URL, get a random 6-character code, and look up the original URL later — all from the terminal.

## Features

- Random 6-character alphanumeric short codes (a–z, A–Z, 0–9)
- Automatic retry on short-code collisions
- Domain case normalization (e.g. `Example.com` → `example.com`)
- Lookup original URL by short code
- Docker Compose setup with automatic database initialization

## How It Works

**Shorten a URL**

1. You enter a long URL.
2. The service strips whitespace and lowercases the domain portion.
3. If the URL is new, a random 6-character code is generated (with collision retry).
4. The mapping is saved to PostgreSQL and the short code is printed.

**Look up a URL**

1. You enter a short code.
2. The app queries the database and prints the original long URL.

This is a CLI prototype — there is no HTTP server or browser redirect. Lookup happens in the terminal, not via a web link.

## Architecture

```
app.py (CLI menu)
    ↓
services.py (business logic — code generation, URL normalization)
    ↓
repository.py (SQL CRUD)
    ↓
PostgreSQL (urls table)
```

The `UrlMapping` model in `models.py` holds the `short_code` and `long_url` pair passed between the service and repository layers.

## Project Structure

```
TinyURL_Proj/
├── app.py              # CLI entry point
├── services.py         # Short-code generation and URL logic
├── repository.py       # Database access layer
├── database.py         # PostgreSQL connection
├── models.py           # UrlMapping data model
├── init.sql            # Database schema (auto-run on first Docker start)
├── requirements.txt    # Python dependencies
├── Dockerfile          # App container image
└── docker-compose.yml  # App + PostgreSQL stack
```

## Quick Start (Docker)

**Prerequisites:** Docker and Docker Compose

```bash
git clone <your-repo-url>
cd TinyURL_Proj
docker-compose up --build
```

In a second terminal, attach to the interactive CLI:

```bash
docker attach tinyurl-app
```

The database table is created automatically on first run via `init.sql`.

To stop: press `Ctrl+P` then `Ctrl+Q` to detach without stopping containers, then run `docker-compose down`.

## Usage

```
1. Shorten URL
2. Get Original URL
3. Exit
Enter Choice: 1
Enter URL: https://Example.com/very/long/path
Short Code: aB3xY9
```

To look up a URL:

```
Enter Choice: 2
Enter Short Code: aB3xY9
https://example.com/very/long/path
```

## Local Run (Without Docker)

**Prerequisites:** Python 3.12, PostgreSQL 16

1. Create the database and run the schema:

```bash
createdb tinyurl
psql tinyurl -f init.sql
```

2. Update `database.py` — change `host="db"` to `host="localhost"`.

3. Install dependencies and run:

```bash
pip install -r requirements.txt
python app.py
```

## Tech Stack

| Layer        | Technology        |
|--------------|-------------------|
| Language     | Python 3.12       |
| Database     | PostgreSQL 16     |
| DB driver    | psycopg3          |
| Containers   | Docker Compose    |

## Limitations

- **CLI only** — no REST API, web UI, or HTTP redirects
- **Dev credentials** — database user/password are hardcoded for local demo use
- **No URL validation** — input is stored as entered (after domain normalization)
