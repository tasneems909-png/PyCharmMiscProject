
const API_URL = "http://127.0.0.1:8000";


// SHOW / HIDE PASSWORD

function togglePassword(id) {
    const passwordField = document.getElementById(id);

    if (passwordField.type === "password") {
        passwordField.type = "text";
    } else {
        passwordField.type = "password";
    }
}


// PASSWORD VALIDATION

function validatePassword(password) {

    if (password.length < 9) {
        return "Password must contain at least 9 characters.";
    }

    if (!/[0-9]/.test(password)) {
        return "Password must contain a number.";
    }

    if (!/[!@#$%^&*]/.test(password)) {
        return "Password must contain a special character.";
    }

    return null;
}


// DISPLAY ERROR MESSAGES

function getErrorMessage(data) {

    if (Array.isArray(data.detail)) {
        return data.detail.map(error => error.msg).join(", ");
    }

    return data.detail || data.message || "Something went wrong.";
}


// LOGOUT

function logout() {

    document.getElementById("welcomeSection").style.display = "none";

    document.getElementById("welcomeMessage").textContent = "";

    document.getElementById("signinForm").reset();

    document.getElementById("signinMessage").textContent =
        "You have logged out.";
}


// SIGN UP

document.getElementById("signupForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    const username = document.getElementById("signupUsername").value;
    const password = document.getElementById("signupPassword").value;
    const message = document.getElementById("signupMessage");

    const validationError = validatePassword(password);

    if (validationError) {
        message.textContent = validationError;
        message.style.color = "red";
        return;
    }

    try {

        const response = await fetch(`${API_URL}/signup`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                username: username,
                password: password
            })

        });

        const data = await response.json();

        message.textContent = response.ok
            ? data.message
            : getErrorMessage(data);

        message.style.color = response.ok ? "green" : "red";

        if (response.ok) {
            document.getElementById("signupForm").reset();
        }

    } catch (error) {

        message.textContent = "Unable to connect to the server.";
        message.style.color = "red";

    }

});


// SIGN IN

document.getElementById("signinForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    const username = document.getElementById("signinUsername").value;
    const password = document.getElementById("signinPassword").value;
    const message = document.getElementById("signinMessage");

    try {

        const response = await fetch(`${API_URL}/signin`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                username: username,
                password: password
            })

        });

        const data = await response.json();

        message.textContent = response.ok
            ? data.message
            : getErrorMessage(data);

        message.style.color = response.ok ? "green" : "red";

        if (response.ok) {

            document.getElementById("welcomeMessage").textContent =
                "Welcome, " + username + "!";

            document.getElementById("welcomeSection").style.display = "block";

            document.getElementById("signinForm").reset();

        }

    } catch (error) {

        message.textContent = "Unable to connect to the server.";
        message.style.color = "red";

    }

});


// UPDATE PASSWORD

document.getElementById("updateForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    const username = document.getElementById("updateUsername").value;
    const existingPassword = document.getElementById("existingPassword").value;
    const newPassword = document.getElementById("newPassword").value;
    const message = document.getElementById("updateMessage");

    const validationError = validatePassword(newPassword);

    if (validationError) {
        message.textContent = validationError;
        message.style.color = "red";
        return;
    }

    try {

        const response = await fetch(`${API_URL}/update/${encodeURIComponent(username)}`, {

            method: "PUT",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                existing_password: existingPassword,
                new_password: newPassword
            })

        });

        const data = await response.json();

        message.textContent = response.ok
            ? data.message
            : getErrorMessage(data);

        message.style.color = response.ok ? "green" : "red";

        if (response.ok) {
            document.getElementById("updateForm").reset();
        }

    } catch (error) {

        message.textContent = "Unable to connect to the server.";
        message.style.color = "red";

    }

});
