const usernameInput = document.querySelector("#username");
const passwordInput = document.querySelector("#password");
const registerButton = document.querySelector("#register-button");
const formStatus = document.querySelector("#form-status");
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
