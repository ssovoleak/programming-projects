document.addEventListener("DOMContentLoaded", function () {
    
    const form = document.getElementById("registrationForm");
    const agreement = document.getElementById("agreement");
    const agreementError = document.getElementById("agreementError");

    if (!form) {
        console.error("Registration form not found");
        return;
    }

    function showError(input, msg) {
        const errorSpan = input.nextElementSibling;
        if (errorSpan) {
            errorSpan.textContent = msg;
            errorSpan.style.color = "red";
        }
        input.classList.add("error-border");
    }

    function clearError(input) {
        const errorSpan = input.nextElementSibling;
        if (errorSpan) {
            errorSpan.textContent = "";
        }
        input.classList.remove("error-border");
    }

    form.addEventListener("submit", function (e) {
        e.preventDefault(); 

        let isValid = true;

        // Grab all inputs
        const firstName = document.getElementById("firstName");
        const lastName = document.getElementById("lastName");
        const mobileNum = document.getElementById("mobileNum");
        const emailAdd = document.getElementById("emailAdd");
        const street = document.getElementById("street");
        const unitNum = document.getElementById("unitNum");
        const suburb = document.getElementById("suburb");
        const state = document.getElementById("state");
        const postCode = document.getElementById("postCode");
        const password = document.getElementById("password");
        const confirmPassword = document.getElementById("confirmPassword");

        // Clear previous errors
        [
            firstName, lastName, mobileNum, emailAdd, street, unitNum,
            suburb, state, postCode, password, confirmPassword
        ].forEach(clearError);
        agreementError.textContent = "";

        // Regex patterns
        const nameRegExp = /^[A-Za-z\s-]+$/;
        const mobileRegExp = /^04\d{8}$/;
        const postcodeRegExp = /^\d{4}$/;
        const emailRegExp = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        const passwordRegExp = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^()\-]).{10,}$/;

        // Validation
        if (!nameRegExp.test(firstName.value.trim())) {
            showError(firstName, "First name may contain only letters, spaces, and hyphens.");
            isValid = false;
        }

        if (!nameRegExp.test(lastName.value.trim())) {
            showError(lastName, "Last name may contain only letters, spaces, and hyphens.");
            isValid = false;
        }

        if (!mobileRegExp.test(mobileNum.value.trim())) {
            showError(mobileNum, "Mobile number must start with 04 and be 10 digits.");
            isValid = false;
        }

        if (!street.value.trim()) {
            showError(street, "Street address cannot be empty.");
            isValid = false;
        }

        if (!unitNum.value.trim()) {
            showError(unitNum, "Unit/House number cannot be empty.");
            isValid = false;
        }

        if (!suburb.value.trim() || !/^[A-Za-z\s-]+$/.test(suburb.value.trim())) {
            showError(suburb, "Suburb may contain only letters and spaces.");
            isValid = false;
        }

        if (!["NSW","VIC","QLD","ACT"].includes(state.value)) {
            showError(state, "Please select a valid state.");
            isValid = false;
        }

        if (!postcodeRegExp.test(postCode.value.trim())) {
            showError(postCode, "Postcode must be 4 digits.");
            isValid = false;
        }

        if (!emailRegExp.test(emailAdd.value.trim())) {
            showError(emailAdd, "Please enter a valid email address.");
            isValid = false;
        }

        if (!passwordRegExp.test(password.value) || password.value.includes(" ")) {
            showError(password, "Password must be 10+ chars, mixed case, number, symbol, no spaces.");
            isValid = false;
        }

        if (password.value !== confirmPassword.value) {
            showError(confirmPassword, "Passwords do not match.");
            isValid = false;
        }

        if (!agreement.checked) {
            agreementError.textContent = "You must agree to the Terms & Privacy Policy.";
            agreementError.style.color = "red";
            isValid = false;
        }

        // If all validations pass, submit form
        if (isValid) {
            form.submit();
        }
    });

});
