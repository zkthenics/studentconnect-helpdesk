# StudentConnect Help Desk (college build)

A Flask web app where students find help articles, create an account, log in and
contact student services. Staff and an admin have their own pages.

> Built during my T Level Digital Software Development coding lessons (college
> checkpoints 9.1 to 11.2), plus my own extensions, marked below.
> Not the same project as [studentconnect-workshops](https://github.com/[you]/studentconnect-workshops),
> my practice build for the OSP.

## What it does
- Help articles, built from Python data with a Jinja loop
- Sign-up with checks in Python and JavaScript; passwords stored as hashes (Werkzeug)
- Log-in, log-out and a private account page (Flask sessions)
- Roles: students sign up; staff and the admin come from `seed.py`; staff-only and admin-only pages
- **My extensions:** contact form with a course drop-down, saved in a `messages` table; JavaScript checks on log-in

## Built with
Python 3, Flask, Jinja, SQLite (sqlite3), HTML, CSS, JavaScript

## Run it
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python3 seed.py
    python3 app.py
Then open http://127.0.0.1:5000

## Test accounts (made by seed.py)
| Role | Email | Password |
|---|---|---|
| admin | admin@northfield.ac.uk | Adminpass1 |
| staff | priya@northfield.ac.uk | Staffpass1 |

## Change log
See [CHANGELOG.md](CHANGELOG.md): one row per lesson, my own work marked "Own extension".
