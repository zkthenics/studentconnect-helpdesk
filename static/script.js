// =====================================================================
// script.js: the JavaScript part of the class project.
// It runs in the BROWSER, on the user's own computer.
// When a form is sent, it checks the boxes first and shows any problems
// straight away, without the page reloading.
// Python checks everything again on the server, because the user can
// switch JavaScript off: JavaScript is the polite sign on the door,
// Python is the lock.
// =====================================================================

console.log("script.js is working");
// ---------------------------------------------------------------------
// PART 1: THE SIGN-UP FORM
// The same four rules as validate_signup() in app.py, with the same messages.
// ---------------------------------------------------------------------

// Find the sign-up form by its id. On any other page this gives null (nothing).
// ✎
// const signupForm = document.getElementById("signup-form");
// if (signupForm) {
//     signupForm.addEventListener("submit", function (event) {
//         event.preventDefault();
//         console.log("The form tried to send. We stopped it.")
//     })
// }
const maxNameLength = 50
const minPasswordLength = 8
const minMessageLength = 10
const maxMessageLength = 500

// PART 1: THE SIGN-UP FORM
// The same four rules as validate_signup() in app.py, with the same messages.

// Find the sign-up form by its id. On any other page this gives null (nothing)
const signupForm = document.getElementById("signup-form");

// Only carry on if this page has the sign-up form.
if (signupForm) {
    // When the form is sent (button is pressed) run this function.
    // "event" holds the details of what just happened.
    signupForm.addEventListener("submit", function (event) {
        // 1. Read eacg box .trim() removes space at the ends
        // .value is whats typed in 
        const name = signupForm.elements["name"].value.trim()
        const email = signupForm.elements["email"].value.trim()
        const password = signupForm.elements["password"].value
        const confirm = signupForm.elements["confirm"].value

        // 2. An empty list for the problems
        const errors = []

        // Rule 1: the name must be filled in. === means "exactly equal to"
        if (name === "") {
            errors.push("Enter your name.")
        } else if (name.length > maxNameLength) {
            errors.push("Your name must be " + maxNameLength + " characters or fewer.")
        }

        // Rule 2: an @, and a dot in the part after the @
        const afterAt = email.split("@").pop()
        if (!email.includes("@") || !afterAt.includes(".")) {
            errors.push("Enter an email address like name@example.com")
        }

        // Rule 3: at least 8 characters, including a number.
        // let (not const) because hasNumber will change
        let hasNumber = false
        for (character of password) {
            if (character >= "0" && character <= "9") {
                hasNumber = true
            }
        }
        
        if (password.length < minPasswordLength || !hasNumber) {
            errors.push("Your password needs at least 8 characters including a number.")
        }

        // Rule 4: the two passwords must match. !== means not equal to 
        if (password !== confirm) {
            errors.push("The two passwords don't match. Type them again.")
        }

        // 3. Show the problems in the empty list on the page.
        const list = document.getElementById("signup-errors")
        const count = document.getElementById("signup-count")
        // clear last time's message (safe: we only ever put "" here)
        list.innerHTML = ""

        // 4. Any problems? Stop the form being sent, and show each one.
        if (errors.length > 0) {
            event.preventDefault(); // cancel the sending: nothing reaches python
            let word = "problems"
            if (errors.length === 1){
                word = "problem"
            }
            count.textContent = errors.length + " " + word + " to fix"
            for (const message of errors) {
                const item = document.createElement("li") // make a new <li>
                //put the words in as plain text (never innerHTML)
                item.textContent = message
                // add it to the list on the page
                list.appendChild(item)



            }
        } else {
            count.textContent = ""
        }


    })

    
}


// ---------------------------------------------------------------------
// PART 2: THE CONTACT FORM
// The same pattern again, with the same rules as validate_contact() in app.py.
// ---------------------------------------------------------------------
// different: 
// 1. No password box, but has a message box and course box
// 2. Message box: must be between 10 and 500 characters
//    Name box: must not be empty
//    Email box: must have a valid email: (@ and a . after at)
//    Course box: must not be empty
// 3. ID's: Name: name, Email: email, Course: course, Message: message - p tag for count - message-count

// The message limits, written once, the same as app.py.
const MIN_MESSAGE_LENGTH = 10;
const MAX_MESSAGE_LENGTH = 500;

const contactForm = document.getElementById("contact-form")

if (contactForm) {
    contactForm.addEventListener("submit", function (event) {
        const name = contactForm.elements["name"].value.trim()
        const email = contactForm.elements["email"].value.trim()
        const course = contactForm.elements["course"].value.trim()
        const message = contactForm.elements["message"].value.trim()

        const errors = []

        if (name === "") {
            errors.push("Enter your name.")
        }

        const afterAt = email.split("@").pop()
        if (!email.includes("@") || !afterAt.includes(".")) {
            errors.push("Enter an email address like name@example.com")
        }

        if (course === "") {
            errors.push("Enter a course.")
        }

        if (message.length < MIN_MESSAGE_LENGTH || message.length > MAX_MESSAGE_LENGTH) {
            errors.push("Your message must be between 10 and 500 characters.")
        }

        const list = document.getElementById("contact-errors")
        const count = document.getElementById("message-count")

        list.innerHTML = ""

        if (errors.length > 0) {
            event.preventDefault()
            for (const mssg of errors) {
                const item = document.createElement("li")
                item.textContent = mssg
                list.appendChild(item)
            }
        }
    })
    
    const messageBox = contactForm.elements["message"]
    const counter = document.getElementById("message-count")

    function updateCounter() {
        const length = messageBox.value.length
        counter.textContent = length + "/" + MAX_MESSAGE_LENGTH + " characters"
        
        // Red while the message is too short, normal once it's long enough.
        if (length < MIN_MESSAGE_LENGTH) {
            counter.classList.add("too-short")
        } else {
            counter.classList.remove("too-short")
        }
    }

    // "input" happens every time the box changes: a key, a paste, a delete
    messageBox.addEventListener("input", updateCounter)

    // Run it once now, in case the box already has text in it (after Python found a problem)
    // Function needs to run: when the page first loads, nobody has typed a key yet, so calling 
    // updateCounter() once immediately sets the starts text to "0/500 characters" and turns it red right away
    
    updateCounter()
}

const loginForm = document.getElementById("login-form")

if (loginForm) {
    loginForm.addEventListener("submit", function (event) {
        const email = loginForm.elements["email"].value.trim()
        const password = loginForm.elements["password"].value

        const errors = []

        const afterAt = email.split("@").pop()
        if (!email.includes("@") || !afterAt.includes(".")) {
            errors.push("Enter an email address like name@example.com")
        }

        if (password === "") {
            errors.push("Enter a password")
        }

        const list = document.getElementById("login-errors")

        list.innerHTML = ""

        if (errors.length > 0) {
            event.preventDefault()
            for (const err of errors) {
                const item = document.createElement("li")
                item.textContent = err
                list.appendChild(item)
            }
        }
    })
}