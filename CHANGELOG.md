# StudentConnect help desk: change log

| Date | Version | What changed | Files |
|---|---|---|---|
| 28 Nov 2026 | v0.1 | Flask app runs locally; shared layout in base.html (header, menu, content block) and a home page | app.py, requirements.txt, templates/base.html, templates/index.html |
| 29 Nov 2026 | v0.2 | Stylesheet: colour variables, base styles, header and menu, buttons, card grid, phone layout | static/style.css |
| 29 Nov 2026 | v0.3 | Help page shows one card per article from the ARTICLES list | app.py, templates/help.html, static/style.css |
| 30 Nov 2026 | v0.4 | Sign-up form checked in Python (name, email, password, match); red and green flash messages; typing kept after a mistake | app.py, templates/signup.html, templates/base.html, static/style.css |
| 2 Dec 2026 | v0.4.1 | Own extension: contact page with a course field and a message, checked in Python, with error and success messages | app.py, templates/contact.html, templates/base.html, static/style.css |
| 4 Dec 2026 | v0.4.2 | Own extension: log-in page linked from the menu, email and password checked in Python | app.py, templates/login.html, templates/base.html |