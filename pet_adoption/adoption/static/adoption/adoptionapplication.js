// Attach submit listener
document.addEventListener("DOMContentLoaded", function(){
    document.getElementById("adoptionForm").addEventListener("submit", function(e) {
        e.preventDefault();
        let valid = true;

    // Clear all previous error messages
        const errorIds = [
            "petError","firstNameError","lastNameError","phoneError","emailError","ownershipError",
            "suburbError","stateError","dwellingError","yardError",
            "otherPetsError","childrenError","reasonError"
        ];
        errorIds.forEach(id => document.getElementById(id).innerText = "");

    // Get all form values
        const pet = document.getElementById("animal_id").value.trim();
        const firstName = document.getElementById("first_name").value.trim();
        const lastName = document.getElementById("last_name").value.trim();
        const phone = document.getElementById("phone_number").value.trim();
        const email = document.getElementById("adopter_email").value.trim();
        const ownership = document.getElementById("ownership").value;
        const suburb = document.getElementById("suburb").value.trim();
        const state = document.getElementById("state").value;
        const dwelling = document.getElementById("dwelling").value;
        const yard = document.getElementById("yard").value;
        const otherPets= document.getElementById("other_pets").value;
        const children = document.getElementById("children").value;
        const reason = document.getElementById("reason").value.trim();

    // Validate each field
        if (pet === "") {
            document.getElementById("petError").innerText = "Please enter the selected pet";
            valid = false;
        }

        if (firstName.length < 3) {
            document.getElementById("firstNameError").innerText = "First Name must be at least 3 characters";
            valid = false;
        }

        if (lastName.length < 2){
            document.getElementById("lastNameError").innerText = "Last Name must be at least 2 characters";
            valid = false;
        }

    // Australian phone validation (10 digits starting with 0)
        if (!/^0\d{9}$/.test(phone)) {
            document.getElementById("phoneError").innerText = "Enter a valid 10-digit phone number starting with 0";
            valid = false;
        }

        if (!/^\S+@\S+\.\S+$/.test(email)) {
            document.getElementById("emailError").innerText = "Enter a valid email address";
            valid = false;
        }

        if (ownership === "") {
            document.getElementById("ownershipError").innerText = "Please select home ownership status";
            valid = false;
        }

        if (suburb === "") {
             document.getElementById("suburbError").innerText = "Please enter your suburb";
             valid = false;
            }

        if (state === "") {
            document.getElementById("stateError").innerText = "Please select your state";
            valid = false;
        }

        if (dwelling === "") {
            document.getElementById("dwellingError").innerText = "Please select dwelling type";
            valid = false;
        }

        if (yard === "") {
            document.getElementById("yardError").innerText = "Please select yard availability/size";
            valid = false;
        }

        if (otherPets === "") {
            document.getElementById("otherPetsError").innerText = "Please select if you have other pets";
            valid = false;
        }

        if (children === "") {
            document.getElementById("childrenError").innerText = "Please select if there are children in household";
            valid = false;
        }

        if (reason.length < 20) {
            document.getElementById("reasonError").innerText = "Reason must be at least 20 characters";
            valid = false;
        }

    // If all validations pass
        if (valid) {
            this.submit();
        }
    });
});
