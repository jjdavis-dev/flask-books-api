from flask import Flask, jsonify, request
import database

print("APP STARTING...")

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "server online!"}), 200


@app.route("/get_books")
def get_books():
    conn = database.get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM books;")
    books = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify(books), 200


@app.route("/get_book/<int:id>")
def get_book(id):
    conn = database.get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM books WHERE id = %s;", (id,))
    book = cur.fetchone()

    cur.close()
    conn.close()

    return jsonify(book), 200


@app.route("/add_book", methods=["POST"])
def add_book():
    data = request.get_json()

    conn = database.get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO books (title, author, genre, year_published)
        VALUES (%s, %s, %s, %s)
        RETURNING *;
        """,
        (
            data["title"],
            data["author"],
            data["genre"],
            data["year_published"]
        )
    )

    new_book = cur.fetchone()
    conn.commit()

    cur.close()
    conn.close()

    return jsonify(new_book), 201


@app.route("/update_book/<int:id>", methods=["PUT"])
def update_book(id):
    data = request.get_json()

    conn = database.get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE books
        SET title = %s, author = %s, genre = %s, year_published = %s
        WHERE id = %s
        RETURNING *;
        """,
        (
            data["title"],
            data["author"],
            data["genre"],
            data["year_published"],
            id
        )
    )

    updated_book = cur.fetchone()
    conn.commit()

    cur.close()
    conn.close()

    return jsonify(updated_book), 200


@app.route("/delete_book/<int:id>", methods=["DELETE"])
def delete_book(id):
    conn = database.get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM books WHERE id = %s RETURNING *;", (id,))
    deleted_book = cur.fetchone()
    conn.commit()

    cur.close()
    conn.close()

    return jsonify({"message": "deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True)