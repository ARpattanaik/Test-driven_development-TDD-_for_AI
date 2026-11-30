import re

from flask import Flask, render_template, request


app = Flask(__name__)


USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9]+$")


def valid_username(username: str) -> bool:
    return bool(USERNAME_PATTERN.fullmatch(username))


@app.route("/", methods=["GET", "POST"])
def registration_form():
    username = request.form.get("username", "")
    if request.method == "POST" and not valid_username(username):
        return (
            render_template(
                "registration.html",
                username=username,
                errors={"username": "Username must contain only ASCII letters and numbers."},
            ),
            400,
        )
    return render_template("registration.html", username=username)


if __name__ == "__main__":
    app.run(debug=True)
