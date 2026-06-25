from flask import Flask, render_template, request, redirect, url_for, g
import sqlite3

app = Flask(__name__)

DATABASE = "data_dev.db"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.route("/")
def index():
    return redirect(url_for("album_index"))


@app.route("/music/album")
def album_index():
    db = get_db()
    albums = db.execute("SELECT * FROM music_album2").fetchall()
    return render_template("music_album/index.html", albums=albums)

@app.route("/music/album/new", methods=["GET", "POST"])
def album_new():
    if request.method == "POST":
        title = request.form["title"]
        artist = request.form["artist"]
        year = request.form["year"]

        db = get_db()
        db.execute(
            "INSERT INTO music_album2 (title, artist, year) VALUES (?, ?, ?)",
            (title, artist, year)
        )
        db.commit()

        return redirect(url_for("album_index"))

    form_fields = """
        <label>Tytuł</label>
        <input class="form-control" type="text" name="title">

        <label class="mt-3">Artysta</label>
        <input class="form-control" type="text" name="artist">

        <label class="mt-3">Rok</label>
        <input class="form-control" type="number" name="year">
    """

    return render_template("music_album/new.html", form_fields=form_fields)


@app.route("/music/album/<int:id>")
def album_show(id):
    db = get_db()
    album = db.execute("SELECT * FROM music_album2 WHERE id=?", (id,)).fetchone()
    return render_template("music_album/show.html", album=album)


# ediyt
@app.route("/music/album/edit/<int:id>", methods=["GET", "POST"])
def album_edit(id):
    db = get_db()
    album = db.execute("SELECT * FROM music_album2 WHERE id=?", (id,)).fetchone()

    if request.method == "POST":
        title = request.form["title"]
        artist = request.form["artist"]
        year = request.form["year"]

        db.execute(
            "UPDATE music_album2 SET title=?, artist=?, year=? WHERE id=?",
            (title, artist, year, id)
        )
        db.commit()

        return redirect(url_for("album_index"))

    form_fields = f"""
        <label>Tytuł</label>
        <input class="form-control" type="text" name="title" value="{album['title']}">

        <label class="mt-3">Artysta</label>
        <input class="form-control" type="text" name="artist" value="{album['artist']}">

        <label class="mt-3">Rok</label>
        <input class="form-control" type="number" name="year" value="{album['year']}">
    """

    #return render_template("music_album/edit.html", form_fields=form_fields)
    return render_template("music_album/edit.html", form_fields=form_fields, album=album)


# @app.route("/music/album/delete/<int:id>", methods=["POST"])
# def album_delete(id):
#     db = get_db()
#     db.execute("DELETE FROM music_album2 WHERE id=?", (id,))
#     db.commit()
#     return redirect(url_for("album_index"))

@app.route("/music/album/delete/<int:id>", methods=["POST"])
def album_delete(id):
    db = get_db()
    db.execute("DELETE FROM music_album2 WHERE id=?", (id,))
    db.commit()
    return redirect(url_for("album_index"))


if __name__ == "__main__":
    app.run(port=55644, debug=True)
