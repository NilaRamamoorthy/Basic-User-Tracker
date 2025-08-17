from flask import Flask

app = Flask(__name__)


# 1️⃣ Route: /user/<name>
@app.route("/user/<name>")
def user(name):
    print(f"[LOG] /user/{name} route accessed")   # Console log
    return f"Welcome, {name.title()}!"


# 2️⃣ Route: /user/<name>/location/<city>
@app.route("/user/<name>/location/<city>")
def user_location(name, city):
    print(f"[LOG] /user/{name}/location/{city} route accessed")  # Console log
    return f"Hi {name.title()}, how is {city.title()}?"


# Run the app
if __name__ == "__main__":
    app.run(debug=False)
