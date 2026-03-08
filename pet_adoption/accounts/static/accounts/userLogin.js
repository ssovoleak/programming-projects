document.addEventListener("DOMContentLoaded", function () {
    console.log("JS loaded correctly");

    const loginForm = document.querySelector("form");
    const message = document.getElementById("loginMessage");

    if (!loginForm || !message) {
        console.error("Login form or message element not found");
        return;
    }

    loginForm.addEventListener("submit", function (e) {
        e.preventDefault(); 

        message.textContent = "";
        message.style.color = "";

        const email = document.getElementById("email").value.trim();
        const password = document.getElementById("password").value;

        if (!email || !password) {
            message.textContent = "Please enter both email and password.";
            message.style.color = "red";
            return;
        }

        // Submit ONLY once after validation
        loginForm.submit();
    });
});
