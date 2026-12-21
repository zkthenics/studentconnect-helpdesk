"""Create the staff accounts. Run it once: python3 seed.py"""
from app import setup, find_user, create_user

# reusing functions you already wrote in app.py

# Staff can't sign up on the website, so we make their accounts here\
# A list of tuples: one tuple per person, three values each
ACCOUNTS = [
    ("Jack Wright", "jackwrite@college.ac.uk", "Staffpass1", "staff"),
    ("Zakariyyah Sayfurrahman", "zakaswell@college.ac.uk", "Staffpass1", "staff"),
    ("Priya Shah", "priyashah@college.ac.uk", "Tutorpass1", "tutor"),
    ("Ada Admin", "admin@northfield.ac.uk", "Adminpass1", "admin")
]

# Makes sure the table exists before adding to it
setup()

# takes one tuple at a time and UNPACKS it into three variables (name, email, password)
for name, email, password, role in ACCOUNTS:
    # Only if theyre not there yet
    if find_user(email) is None:
        create_user(name, email, password, role=role)
        print(f"Created {role} account:", email)
    else:
        # print statements used, because python3 seed.py runs in terminal
        # and if you run it, it would be silent so print gives you terminal feedback if it worked
        print("Already exists:", email)