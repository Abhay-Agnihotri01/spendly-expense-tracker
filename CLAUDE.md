# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is **Spendly**, a Flask-based expense tracking web application. It's a multi-step educational project where students progressively implement features. The codebase currently has the landing pages and placeholder routes, with the database layer not yet implemented.

## Common Commands

```bash
# Run the development server
python app.py

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest

# Run a single test file
pytest tests/test_filename.py

# Run tests with verbose output
pytest -v
```

The app runs on `http://localhost:5001` in debug mode.

## Architecture

```
app.py           # Flask application and route handlers
database/db.py   # SQLite database module (not yet implemented)
templates/       # Jinja2 HTML templates
  base.html      # Base layout with navbar and footer
  landing.html   # Homepage with hero section and features
  login.html     # Login page
  register.html  # Registration page
  terms.html     # Terms and conditions
  privacy.html   # Privacy policy
static/
  css/           # Stylesheets (style.css, landing.css)
  js/main.js     # Client-side JavaScript
```

The database file (`expense_tracker.db`) is excluded from version control.

## Development Notes

- Routes in `app.py` under "Placeholder routes" section are stubs awaiting implementation (logout, profile, add/edit/delete expenses)
- The `database/db.py` file is currently a scaffold with comments indicating what functions need to be implemented (`get_db()`, `init_db()`, `seed_db()`)
- The app uses SQLite with foreign keys enabled
- Authentication uses Werkzeug for password hashing