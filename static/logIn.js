// Show / hide the password when the eye button is clicked
const toggleBtn = document.getElementById("togglePassword");
const passwordInput = document.getElementById("password");

if (toggleBtn && passwordInput) {
    toggleBtn.addEventListener("click", () => {
        const isHidden = passwordInput.type === "password";

        passwordInput.type = isHidden ? "text" : "password";
        // the "showing" class makes CSS draw the line through the eye
        toggleBtn.classList.toggle("showing", isHidden);
        toggleBtn.setAttribute("aria-label", isHidden ? "Hide password" : "Show password");
    });
}
