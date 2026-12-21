"""Create the staff accounts. Run it once: python3 seed.py"""
from app import setup, find_user, create_user

# reusing functions you already wrote in app.py

# Staff can't sign up on the website, so we make their accounts here\
# A list of tuples: one tuple per person, three values each
STAFF = [
    ("Jack Wright", "jackwrite@college.ac.uk", "Staffpass1"),
    ("Zakariyyah Sayfurrahman", "zakaswell@college.ac.uk", "Staffpass1"),
]

TUTOR = [
    ("Priya Shah", "priyashah@college.ac.uk", "Tutorpass1")
]

# Makes sure the table exists before adding to it
setup()

# takes one tuple at a time and UNPACKS it into three variables (name, email, password)
for name, email, password in STAFF:

    # Only if theyre not there yet
    if find_user(email) is None:
        create_user(name, email, password, role="staff")
        print("Created staff account:", email)
    else:
        # print statements used, because python3 seed.py runs in terminal
        # and if you run it, it would be silent so print gives you terminal feedback if it worked
        print("Already exists:", email)

for name, email, password in TUTOR:
    if find_user(email) is None:
        create_user(name, email, password, role="tutor")
        print("Create tutor account:", email)
    else:
        print("Already exists", email)