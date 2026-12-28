# StudentConnect help desk: change log

| Date | Version | What changed | Files |
|---|---|---|---|
| 28 Nov 2026 | v0.1 | Flask app runs locally; shared layout in base.html (header, menu, content block) and a home page | app.py, requirements.txt, templates/base.html, templates/index.html |
| 29 Nov 2026 | v0.2 | Stylesheet: colour variables, base styles, header and menu, buttons, card grid, phone layout | static/style.css |
| 29 Nov 2026 | v0.3 | Help page shows one card per article from the ARTICLES list | app.py, templates/help.html, static/style.css |
| 30 Nov 2026 | v0.4 | Sign-up form checked in Python (name, email, password, match); red and green flash messages; typing kept after a mistake | app.py, templates/signup.html, templates/base.html, static/style.css |
| 2 Dec 2026 | v0.4.1 | Own extension: contact page with a course field and a message, checked in Python, with error and success messages | app.py, templates/contact.html, templates/base.html, static/style.css |
| 4 Dec 2026 | v0.4.2 | Own extension: log-in page linked from the menu, email and password checked in Python | app.py, templates/login.html, templates/base.html static/style.css |
| 9 Dec 2026 | v0.5 | Javascript checks on the sign-up form, with the same rules and messages as Python | static/script.ks, templates/signup.html, templates/base.html, static/style.css
| 12 Dec 2026 | v0.5.1 | Own extension: JavaScript checks on the log-in form, the same as sign-up | static/script.js, templates/login.html |
| (17 Dec 2026) | v0.6 | Accounts saved in SQLite with hashed passwords; duplicate emails refused | app.py |
| (17 Dec 2026) | v0.6.2 | Own extension: log-in page checks the email and password against the database with check_password_hash | app.py |
| (19 Dec 2026) | v0.8 | Sessions: the app remembers who's logged in; log out; private account page | app.py, base.html, account.html, style.css |
| (28 Dec 2026) | v0.9.1 | Fix: log out goes to the home page; a password whose only digit is 0 is accepted in JavaScript; unused validate_login() removed | app.py, static/script.js, static/style.css, templates/base.html |