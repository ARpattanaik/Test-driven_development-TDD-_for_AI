from flask import Flask, render_template


app = Flask(__name__)


@app.get("/")
def registration_form():
    return render_template("registration.html")


if __name__ == "__main__":
    app.run(debug=True)
