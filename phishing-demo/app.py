"""
Harmless phishing training site.
Does NOT send emails, does NOT attack people.
Just logs form submissions for awareness demo.
"""

from flask import Flask, render_template_string, request

app = Flask(__name__)

template = """
<h2>Training Login Portal</h2>
<form method="POST">
    Username: <input name="username" /><br><br>
    Password: <input name="password" type="password" /><br><br>
    <button type="submit">Login</button>
</form>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        with open("phishing_log.txt", "a") as f:
            f.write(f"{request.form['username']} | {request.form['password']}\n")
        return "This was a phishing training demo. No real credentials were stored."

    return render_template_string(template)

if __name__ == "__main__":
    app.run(port=8080)
