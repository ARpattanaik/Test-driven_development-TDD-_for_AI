const usernameInput = document.querySelector("#username");
const passwordInput = document.querySelector("#password");
const registerButton = document.querySelector("#register-button");
const formStatus = document.querySelector("#form-status");
const passwordToggle = document.querySelector("#password-toggle");
const passwordToggleLabel = document.querySelector("#password-toggle-label");
const asciiPunctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~";

function hasValidUsername(value) {
  return /^[A-Za-z0-9]+$/.test(value);
}

function hasValidPassword(value) {
  return value.length >= 6
    && /[A-Z]/.test(value)
    && /[a-z]/.test(value)
    && /[0-9]/.test(value)
    && [...value].some((character) => asciiPunctuation.includes(character));
}

function updateRegisterButton() {
  const isValid = hasValidUsername(usernameInput.value) && hasValidPassword(passwordInput.value);
  registerButton.disabled = !isValid;
  formStatus.textContent = isValid
    ? "Ready to register."
    : "Complete both fields to register.";
}

usernameInput.addEventListener("input", updateRegisterButton);
passwordInput.addEventListener("input", updateRegisterButton);

passwordToggle.addEventListener("click", () => {
  const isHidden = passwordInput.type === "password";
  passwordInput.type = isHidden ? "text" : "password";
  passwordToggle.setAttribute("aria-pressed", String(isHidden));
  passwordToggleLabel.textContent = isHidden ? "Hide password" : "Show password";
});
