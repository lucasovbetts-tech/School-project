// Show / hide the password when the eye button is clicked
const toggleBtn = document.getElementById("togglePassword");
const passwordInput = document.getElementById("password");

if (toggleBtn && passwordInput) {
    toggleBtn.addEventListener("click", () => {
        const isHidden = passwordInput.type === "password";

        passwordInput.type = isHidden ? "text" : "password";
        toggleBtn.classList.toggle("showing", isHidden);
    });
}
