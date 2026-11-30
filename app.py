import re
import string

from flask import Flask, render_template, request


app = Flask(__name__)


USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9]+$")


def valid_username(username: str) -> bool:
    return bool(USERNAME_PATTERN.fullmatch(username))


def valid_password(password: str) -> bool:
    return (
        len(password) >= 6
        and bool(re.search(r"[A-Z]", password))
        and bool(re.search(r"[a-z]", password))
        and bool(re.search(r"[0-9]", password))
        and any(character in string.punctuation for character in password)
    )


@app.route("/", methods=["GET", "POST"])
def registration_form():
    username = request.form.get("username", "")
    if request.method == "POST":
        errors = {}
        if not valid_username(username):
            errors["username"] = "Username must contain only ASCII letters and numbers."
        password = request.form.get("password", "")
        if not valid_password(password):
            errors["password"] = (
                "Password must be at least 6 characters and include uppercase, lowercase, "
                "a digit, and ASCII punctuation."
            )
        if not errors:
            return render_template(
                "registration.html",
                username=username,
                success=f"Registration complete for {username}.",
            )
        return (
            render_template(
                "registration.html",
                username=username,
                errors=errors,
            ),
            400,
        )
    return render_template("registration.html", username=username)


if __name__ == "__main__":
    app.run(debug=True)
