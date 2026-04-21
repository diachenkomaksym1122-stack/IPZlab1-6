from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret"

albums = [
    {"id": 1, "title": "First Album", "description": "Debut album"},
    {"id": 2, "title": "Second Album", "description": "Second release"}
]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/history")
def history():
    return render_template("history.html")

@app.route("/albums")
def album_list():
    return render_template("albums.html", albums=albums)

@app.route("/album/<int:album_id>")
def album_detail(album_id):
    album = next((a for a in albums if a["id"] == album_id), None)
    return render_template("album_detail.html", album=album)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "admin":
            session["user"] = "admin"
            return redirect(url_for("album_list"))
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))

@app.route("/add", methods=["GET", "POST"])
def add_album():
    if "user" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        new_id = max([a["id"] for a in albums]) + 1 if albums else 1
        albums.append({
            "id": new_id,
            "title": request.form["title"],
            "description": request.form["description"]
        })
        return redirect(url_for("album_list"))
    return render_template("edit_album.html")

@app.route("/delete/<int:album_id>")
def delete_album(album_id):
    if "user" not in session:
        return redirect(url_for("login"))
    global albums
    albums = [a for a in albums if a["id"] != album_id]
    return redirect(url_for("album_list"))

@app.route("/edit/<int:album_id>", methods=["GET", "POST"])
def edit_album(album_id):
    if "user" not in session:
        return redirect(url_for("login"))
    album = next((a for a in albums if a["id"] == album_id), None)
    if request.method == "POST":
        album["title"] = request.form["title"]
        album["description"] = request.form["description"]
        return redirect(url_for("album_list"))
    return render_template("edit_album.html", album=album)

if __name__ == "__main__":
    app.run(debug=True)
