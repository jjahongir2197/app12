cfrom flask import Flask, render_template, request, session, redirect

app = Flask(__name__)
app.secret_key = "chat123"

messages = []

@app.route("/", methods=["GET", "POST"])
def chat():
    if request.method == "POST":
        user = session.get("user", "Guest")
        msg = request.form["msg"]
        messages.append(f"{user}: {msg}")
        return redirect("/")

    return render_template("chat.html", messages=messages)

@app.route("/login")
def login():
    session["user"] = "Jahongir"
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
