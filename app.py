# =====================================================================
# app.py: the Python part of the class project (StudentConnect help desk).
# It runs on the SERVER. For every address the browser asks for, it
# decides which page to send back, and it checks every form that is sent.
# ✎
# The file has five parts, always in this order:
#   1. Imports and set-up      bring in Flask and create the app
#   2. The rules               the limits, written once
#   3. The checking functions  look at what the user typed, return the problems
#   4. The data                the help articles
#   5. The routes              one function per page, then start the server
# =====================================================================


# ---------------------------------------------------------------------
# PART 1: IMPORTS AND SET-UP
# ---------------------------------------------------------------------

# Bring in the six Flask tools this file uses.
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash, session


# from - Tells Python where to look for a specific tool instead of loading a massive library
# werkzeug.security:
# werkzeug - hidden engine that powers Flask (automatically installed when you installed Flask)
# .security - specific toolbox inside werkzeug that handles password protection

# import - tells Python to pull the next two functions into app.py so you can use them

# 1. generate_password_hash - used in signup in "create_user" - shreds a plain password and scrambles it into a long unreadable code
# to prevent hackers from reading the real password in your database

# 2. check_password_hash - used in login "login()" route - takes the saved hash from your database
# and the plain password the user typed, scrambles typed and gives back True (match) /False (wrong password)
from werkzeug.security import generate_password_hash, check_password_hash

# Create the app. __name__ tells Flask where this file is, so it can
# find the templates/ and static/ folders that sit next to it.
app = Flask(__name__)


# Flask needs a secret key before flash() can keep a message between pages.
# A real website keeps this secret out of the code.
app.secret_key = "dev-only-we-will-remove-this-later"

# Plain constant holding the file name
# ALL CAPS means you only type the name once
# get_db() uses it to open that exact file in your project folder
DATABASE = "studentconnect.db"

# ---------------------------------------------------------------------
# PART 2: THE RULES
# Each limit is written once, in CAPITALS. Every check and every message
# uses these names, so changing a rule means changing one line.
# ---------------------------------------------------------------------

MAX_NAME_LENGTH = 50  # the longest name allowed
MIN_PASSWORD_LENGTH = 8  # the shortest password allowed
MIN_MESSAGE_LENGTH = 10  # the shortest contact message allowed
MAX_MESSAGE_LENGTH = 500  # the longest contact message allowed

# PART 3: THE DATABASE
# Every database function has the same shape:
# open a connection, send the SQL, save (commit) if it changed something, close.
# ---------------------------------------------------------------------


# Opens the database, every other database function calls it
def get_db():
    """Open a connection to the database file (SQLite makes the
    file if it isn't there)"""

    # DATABASE - Reads your constant at top ("studentconnect.db")
    # sqlite3.connect(...) - Uses Python's sqlite3 tool to open a live "phone line" to "studentconnect.db"
    # IF the file doesn't exist yet, SQLite creates an empty one
    db = sqlite3.connect(DATABASE)

    # lets you read columns by name instead of position indexes
    db.row_factory = sqlite3.Row

    # return - hands that connection to whoever called get_db()
    # and gets rows it can read by name
    return db


def setup():
    """Create the tables if they don't exist yet.
    Safe to run every time the app starts."""

    # calls it and keeps the connection in a variable called db
    db = get_db()

    # sends one piece of SQL to the database
    db.execute(""" 
    -- sql
        -- Make a new table, only if there isnt one called that already, with the table name
        CREATE TABLE IF NOT EXISTS users (
            -- 1. COLUMN NAMES 2. TYPE OF DATA (INTEGERS OR TEXT) 3. CONSTRAINTS
            -- PRIMARY KEY - IDENTIFIES EACH ROW WITH A UNIQUE KEY
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            -- NOT NULL : Can't be left out
            name TEXT NOT NULL,
            -- UNIQUE : one account per email 
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'student'

            )
    -- endsql
    """)

    # for messages in contact,
    # a separate db.execute() because it only runs one SQL sentence at a time
    db.execute("""
    -- sql
        CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT ,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        course TEXT NOT NULL,
        message TEXT NOT NULL
        )
    -- endsql
    """)

    db.commit()  # save the changes
    db.close()  # hangs up the connection, always close what you open


def create_user(name, email, password, role="student"):
    """Save a new account. Only a hash of the password is stored"""
    db = get_db()
    # DML: add one row. Each ? is a placeholder, filled from the brackets below in the same order
    db.execute(
        # adds a row to the users table
        "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
        # tuples of values for the three slots in the same order as the columns
        (name, email, generate_password_hash(password), role),
    )

    db.commit()
    db.close()


def find_user(email):
    """Return the account with this email, as a row, or None if there isn't one"""
    db = get_db()

    user = db.execute(" SELECT * FROM users WHERE email = ?", (email,)).fetchone()

    db.close()

    return user


def create_message(name, email, course, message):
    """Save the account details and message sent in contact us form"""
    db = get_db()
    db.execute(
        "INSERT INTO messages (name, email, course, message) VALUES (?, ?, ?, ?)",
        (name, email, course, message),
    )

    db.commit()
    db.close()


# ---------------------------------------------------------------------
# PART 4: THE CHECKING FUNCTIONS
# Each function is given what the user typed and RETURNS what it found.
# It doesn't print anything: the route that called it decides what to do.
# ---------------------------------------------------------------------


def password_error(password):
    """Return a message if the password is too weak, or None if it's fine."""
    # Step 1: look through the password for a digit (0 to 9).
    has_number = False  # we haven't found a digit yet
    for character in password:  # look at each character in turn
        if character.isdigit():  # is this one a digit?
            has_number = True  # yes: remember that we found one

    # Step 2: too short, or no digit? Send back the message.
    if len(password) < MIN_PASSWORD_LENGTH or not has_number:
        return f"Your password needs at least {MIN_PASSWORD_LENGTH} characters, including a number."

    # Step 3: we only get here if both checks passed. None means "no problem".
    return None


def email_error(email):
    """Return a message if the email doesn't look like an email, or None if it's fine."""
    # The part after the @, for example "college.ac.uk" in "sam@college.ac.uk".
    after_at = email.split("@")[-1]
    # It needs an @, and a dot somewhere after the @.
    if "@" not in email or "." not in after_at:
        return "Enter an email address like name@example.com"

    return None


def validate_signup(name, email, password, confirm):
    """Check the sign-up form. Return a list of problems: an empty list means it's fine."""
    # An empty list. Every problem we find gets added to the end of it.
    errors = []

    # Rule 1: the name must be filled in, and not too long.
    if name == "":
        errors.append("Enter your name.")
    elif len(name) > MAX_NAME_LENGTH:
        errors.append(f"Your name must be {MAX_NAME_LENGTH} characters or fewer.")

    # Rule 2: the email must look like an email.
    problem = email_error(email)  # a message, or None
    if problem is not None:
        errors.append(problem)

    # Rule 3: the password must be long enough and contain a number.
    problem = password_error(password)  # a message, or None
    if problem is not None:
        errors.append(problem)

    # Rule 4: the two password boxes must match.
    if password != confirm:
        errors.append("The two passwords don't match. Type them again.")

    # Send the whole list back to the route that asked.
    return errors


def validate_contact(name, email, course, message):
    # Check the contact form. Return a list of problems: an empty list means it's fine.
    errors = []

    # Rule 1: the name must be filled in.
    if name == "":
        errors.append("Enter your name.")

    # Rule 2: the email must look like an email (the same check as sign-up).
    problem = email_error(email)
    if problem is not None:  # is not None
        errors.append(problem)

    if course == "":
        errors.append("Enter a course.")

    # Rule 3: the message must be between 10 and 500 characters.
    if len(message) < MIN_MESSAGE_LENGTH or len(message) > MAX_MESSAGE_LENGTH:
        errors.append("Your message must be between 10 and 500 characters.")

    return errors


def validate_login(email, password):
    errors = []

    # 1. Format check
    problem = email_error(email)
    if problem is not None:
        errors.append(problem)

    # 2. Blank password check
    if password == "":
        errors.append("Please enter a password.")

    # Stop early if basic checks fialed
    if errors:
        return errors

    return errors


# ---------------------------------------------------------------------
# PART 5: THE DATA
# A list (square brackets) of dictionaries (curly brackets).
# Each dictionary is one help article, with three keys.
# ---------------------------------------------------------------------

ARTICLES = [
    {
        "title": "I can't log into the system",
        "category": "IT",
        "body": "Check that your username and password are correct, and that Caps Lock is off. If you've forgotten your password, reset it. If that doesn't work, contact IT Support.",
    },
    {
        "title": "How do I reset my password?",
        "category": "IT",
        "body": "Go to the login page and select the 'Forgot Password' option. Follow the instructions sent to your registered email address. If you do not receive an email, contact IT Support.",
    },
    {
        "title": "How do I contact my tutor?",
        "category": "STAFF",
        "body": "You can find your tutor's contact details through the student portal or your course information page. If you cannot find their details, contact Student Support for assistance.",
    },
    {
        "title": "My attendance has been marked incorrectly",
        "category": "ATTENDANCE",
        "body": "If you believe your attendance record is incorrect, contact your tutor or the Attendance Department. Provide the date, module name and class details so your record can be checked.",
    },
    {
        "title": "How can I check my attendance record?",
        "category": "ATTENDANCE",
        "body": "Log into the student portal and navigate to the attendance section to view your attendance record. If information is missing or incorrect, contact the Attendance Department.",
    },
    {
        "title": "How to connect to college WiFi",
        "category": "STUDENTS",
        "body": "Sign in with your college username and password",
    },
]


# ARTICLES in capitals (constant) -> never changes while app runs
# every key:value pair must have commas after each item
# more than one dict, needs comma after closing curly bracket

# ---------------------------------------------------------------------
# PART 6: THE ROUTES
# A route joins an ADDRESS (like /help) to a FUNCTION.
# When the browser asks for that address, Flask runs the function,
# and whatever the function RETURNS is what the browser gets back.
# ---------------------------------------------------------------------


# The home page, at the address "/".
@app.route("/")
def home():

    return render_template("index.html")


# The help page, at the address "/help".
@app.route("/help")
def help_page():
    # Send back help.html, and hand it the ARTICLES list under the name "articles".
    return render_template("help.html", articles=ARTICLES)


# The sign-up page. GET = the user opened the page. POST = the user sent the form.
@app.route("/signup", methods=["GET", "POST"])
def signup():
    # Was the form sent (POST)?
    if request.method == "POST":
        # 1. Read each box, using its name="..." attribute from the HTML.
        # .strip() removes spaces at the ends
        name = request.form.get("name", "").strip()
        # lower case, so Sam@ and sam@ match
        email = request.form.get("email", "").strip().lower()
        # passwords are kept exactly as typed
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")
        # 2. Check everything. We get back a list of problems.
        errors = validate_signup(name, email, password, confirm)

        if not errors and find_user(email) is not None:
            errors.append("There's already an account with email. Try logging in.")
            email = ""

        # 3. Problems? Flash each one in red, and show the form again with their typing kept.

        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("signup.html", name=name, email=email)

        create_user(name, email, password)
        # 4. No problems: a green message, then send the browser to the home page.
        flash("Account created!", "success")
        return redirect(url_for("home"))

    # Not a POST, so it's a GET: the user just opened the page. Show the empty form.
    return render_template("signup.html")


# The contact page: the same pattern as sign-up, with three boxes.
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        course = request.form.get("course", "").strip()
        message = request.form.get("message", "").strip()

        # 2. Check them.
        errors = validate_contact(name, email, course, message)

        # 3. Problems? Flash them, and show the form again with everything they typed.
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template(
                "contact.html", name=name, email=email, course=course, message=message
            )

        create_message(name, email, course, message)
        flash("Thanks we've got your message.", "success")
        return redirect(url_for("home"))

    # A GET: show the empty form.
    return render_template("contact.html")


@app.route("/login", methods=["POST", "GET"])
def login():

    if request.method == "POST":
        # 1.  Read boxes (lowercase email, keep password exact)
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # finds the user immediately after reading the boxes and if
        # if box is empty or mistyped find_user(email) returns None
        user = find_user(email)

        # Check, and flashes the error message, returning the login again
        if user is None or not check_password_hash(user["password_hash"], password):
            flash("That email and password don't match. Please try again.", "error")
            return render_template("login.html", email=email)

        # Remember who's logged in, until they log out
        session["user_id"] = user["id"]
        session["name"] = user["name"]
        session["role"] = user["role"]

        # Grab the name from column name for "name" in the users table
        flash(f"Welcome back! {user['name']}", "success")
        return redirect(url_for("home"))

    # GET: user just opened /login
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You've logged out.", "success")
    return redirect(url_for("account"))


@app.route("/account")
def account():
    if "user_id" not in session:
        flash("Please log in to see that page.", "error")
        return redirect(url_for("login"))
    return render_template("account.html")


# Your turn - extension
@app.route("/settings")
def settings():
    if "user_id" not in session:
        flash("Please log in to see that page.", "error")
        return redirect(url_for("login"))
    return render_template("settings.html")

# Creating staff dashboard route
@app.route("/dashboard")
def dashboard():
    if session.get("role") != "staff":
        flash("Only staff can see that page.", "error")
        return redirect(url_for("home"))
    return render_template("dashboard.html")

@app.route("/tutor")
def tutor():
    if session.get("role") != "tutor":
        flash("Only tutors can see that page.", "error")
        return redirect(url_for("home"))
    return render_template("tutor.html")

@app.route("/admin/staff", methods=["GET", "POST"])
def admin_staff():
    # Safety guard gate
    if session.get("role") != "admin":
        flash("Only admins can see that page.", "error")
        return redirect(url_for("home"))

    # POST 
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        errors = validate_signup(name, email, password, password)
        if not errors and find_user(email) is not None:
            errors.append("There's already an account with that email.")

        if errors:
            for error in errors:
                flash(error, "error")
        else:
            create_user(name, email, password, role="staff")
            flash(f"Staff account created for {name}.", "success")
        return redirect(url_for("admin_staff"))
    
    db = get_db()
    # Python will run this SQL query and saves the list of staff rows in variable staff
    staff = db.execute("SELECT name, email FROM users WHERE role = 'staff' ORDER BY name").fetchall()
    db.close()

    # passes the staff list into the HTML template
    return render_template("admin_staff.html", staff=staff)



    

# ---------------------------------------------------------------------
# START THE SERVER
# These lines only run when you start this file yourself (python3 app.py),
# not when another program imports it.
# ---------------------------------------------------------------------
if __name__ == "__main__":
    setup()
    app.run(debug=True, port=5001)
