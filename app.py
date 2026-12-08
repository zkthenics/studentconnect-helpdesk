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
from flask import Flask, render_template, request, redirect, url_for, flash

# Create the app. __name__ tells Flask where this file is, so it can
# find the templates/ and static/ folders that sit next to it.
app = Flask(__name__)

# Flask needs a secret key before flash() can keep a message between pages.
# A real website keeps this secret out of the code.
app.secret_key = "dev-only-we-will-remove-this-later"


# ---------------------------------------------------------------------
# PART 2: THE RULES
# Each limit is written once, in CAPITALS. Every check and every message
# uses these names, so changing a rule means changing one line.
# ---------------------------------------------------------------------

MAX_NAME_LENGTH = 50        # the longest name allowed
MIN_PASSWORD_LENGTH = 8     # the shortest password allowed
MIN_MESSAGE_LENGTH = 10     # the shortest contact message allowed
MAX_MESSAGE_LENGTH = 500    # the longest contact message allowed


# ---------------------------------------------------------------------
# PART 3: THE CHECKING FUNCTIONS
# Each function is given what the user typed and RETURNS what it found.
# It doesn't print anything: the route that called it decides what to do.
# ---------------------------------------------------------------------

def password_error(password):
    """Return a message if the password is too weak, or None if it's fine."""
    # Step 1: look through the password for a digit (0 to 9).
    has_number = False # we haven't found a digit yet
    for character in password: # look at each character in turn
        if character.isdigit(): # is this one a digit?
            has_number = True # yes: remember that we found one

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

USERS = {
    "zaksayfurrahman@gmail.com": {
        "name": "Zakariyyah Sayfurrahman",
        "password": "zakariyyah1234",
    },
}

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
    problem = email_error(email) # a message, or None
    if problem is not None:
        errors.append(problem)

    # Rule 3: block duplicated emails
    elif email in USERS:
        errors.append("An account with that email already exists.")
    
    # Rule 4: the password must be long enough and contain a number.
    problem = password_error(password) # a message, or None
    if problem is not None:
        errors.append(problem)

    # Rule 5: the two password boxes must match.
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
    if problem is not None: # is not None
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

    # 3. Credential matching against USERS
    if email not in USERS: # email check first
        errors.append("No account found with that email address.")
    # password check next: getting value of password key and comparing it to password written from the arguments
    elif USERS[email]["password"] != password: 
        errors.append("Incorrect password. Please try again.")

    return errors
# ---------------------------------------------------------------------
# PART 4: THE DATA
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
# PART 5: THE ROUTES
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

        # 3. Problems? Flash each one in red, and show the form again with their typing kept.

        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("signup.html", name=name, email=email)

        USERS[email] = {
            "name": name,
             "password": password,
            }

        # 4. No problems: a green message, then send the browser to the home page.
        flash("Account created! Please log in.", "success")
        return redirect(url_for("login"))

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
            return render_template("contact.html", name=name, email=email, course=course, message=message)
            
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

        # 2. Check rules
        errors = validate_login(email, password)

        # 3. Mistakes? Flash red, reload login form with email kept
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("login.html", email=email)

        # Valid! Grab saved name from USERS and greet them
        user_name = USERS[email]["name"]
        flash(f"Welcome back! {user_name}", "success")
        return redirect(url_for('home'))

    # GET: user just opened /login
    return render_template("login.html")



# ---------------------------------------------------------------------
# START THE SERVER
# These lines only run when you start this file yourself (python3 app.py),
# not when another program imports it.
# ---------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5001)

