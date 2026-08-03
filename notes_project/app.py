from flask import Flask, render_template, request, redirect
import mariadb

app = Flask(__name__)

db = mariadb.connect(
    host="localhost",
    user="root",
    password="123",
    database="notes"
)

cursor = db.cursor()


@app.route("/")
def home():
    cursor.execute("SELECT * FROM notedb ORDER BY note_id DESC")
    notes = cursor.fetchall()
    return render_template("index.html", notes=notes)


@app.route("/add", methods=["POST"])
def add_note():
    title = request.form["title"]
    body = request.form["body"]

    cursor.execute(
        "INSERT INTO notedb (note_title, note_body) VALUES (?, ?)",
        (title, body)
    )
    db.commit()

    return redirect("/")


@app.route("/delete/<int:id>")
def delete_note(id):
    cursor.execute("DELETE FROM notedb WHERE note_id = ?", (id,))
    db.commit()

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
