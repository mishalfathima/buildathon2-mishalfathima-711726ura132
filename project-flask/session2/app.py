from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello from Flask! 👋</h1>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)
# Go into the session2 folder (from the main repo folder; from session1 use: cd ../session2)



# Start the web server, then open http://127.0.0.1:8000 (Ctrl+C to stop)

@app.route("/about")
def about():
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"


@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"

from flask import Flask, render_template

app = Flask(__name__)
messages = []


@app.route("/")
def home():
    return render_template("index.html", messages=messages)


from flask import Flask, render_template, request


@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name")
    message = request.form.get("message")
    return f"Got it! {name} says: {message}"
from flask import Flask, render_template, request, redirect


@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if name and message:
        messages.append({"name": name, "message": message})
    return redirect("/")



