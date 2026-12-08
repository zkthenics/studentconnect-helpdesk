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
const signupForm = document.getElementById("signup-form");
if (signupForm) {
    signupForm.addEventListener("submit", function (event) {
        event.preventDefault();
        console.log("The form tried to send. We stopped it.")
    })
}

// Only carry on if this page has the sign-up form.
// ✎
    // When the form is sent (the button is pressed), run this function.
    // "event" holds the details of what just happened.
    // ✎
        // 1. Read each box. .trim() removes spaces at the ends, like Python's .strip().
        // ✎

        // 2. An empty list for the problems, like errors = [] in Python.
        // ✎

        // Rule 1: the name must be filled in. === means "is exactly equal to".
        // ✎

        // Rule 2: an @, and a dot in the part after the @.
        // ! means "not" and || means "or". .pop() takes the last piece, like [-1] in Python.

        // ✎

        // Rule 3: at least 8 characters, including a number.
        // let (not const) because hasNumber WILL change.
        // ✎
            // A character between "0" and "9" is a digit. && means "and".
            // ✎

        // Rule 4: the two passwords must match. !== means "is not equal to".
        // ✎

        // 3. Show the problems in the empty list on the page.
        // ✎
        // clear last time's messages (safe: we only ever put "" here)
        // ✎

        // 4. Any problems? Stop the form being sent, and show each one.
        // ✎
            // cancel the sending: nothing reaches Python
            // ✎
                // make a new <li>
                // put the words in as plain text (never innerHTML)
                // ✎
                // add it to the list on the page
                // ✎
        // No problems: we do nothing, so the form is sent to Python as normal.
    // ✎


// ---------------------------------------------------------------------
// PART 2: THE CONTACT FORM
// The same pattern again, with the same rules as validate_contact() in app.py.
// ---------------------------------------------------------------------

// The message limits, written once, the same as app.py.
const MIN_MESSAGE_LENGTH = 10;
const MAX_MESSAGE_LENGTH = 500;

// ✎

// ✎
        // 1. Read the three boxes.
        // ✎

        // 2. Collect the problems.
        // ✎

        // ✎

        // 3. Clear the old messages, then show the new ones and stop the form if there are any.

        // ✎

    // Finished early: a live character counter under the message box.
    // ✎

    // A function that rewrites the counter. We call it now, and again on every key.
    // ✎
        // Red while the message is too short, normal once it's long enough.
        // ✎

    // "input" happens every time the box changes: a key, a paste, a delete.
    // ✎
    // Run it once now, in case the box already has text in it (after Python found a problem).

    // ✎
