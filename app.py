# db banayenge isse
import sqlite3 

from flask import Flask, render_template, request
from detector import detect

# flask app banaya
app = Flask(__name__)


# yaha db banaya
def init_db():
    conn = sqlite3.connect('phishing.db')
    cursor = conn.cursor()

    # table banegi
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            result TEXT
        )
    ''')

    conn.commit()
    conn.close()


# table mei data save krne k liye
def save_to_db(url, result):
    conn = sqlite3.connect('phishing.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO urls (url, result) VALUES (?, ?)",
        (url, result)
    )

    conn.commit()
    conn.close()


# main page
@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    reasons = []
    score = 0
    result_class = ""

    if request.method == "POST":
        url = request.form["url"]

        # detector function call
        result, reasons, score = detect(url)

        # save to db
        save_to_db(url, str(result))

        # UI ke liye class (color coding)
        if str(result).lower() == "safe":
            result_class = "safe"
        else:
            result_class = "phishing"

    return render_template(
        "index.html",
        result=result,
        reasons=reasons,
        score=score,
        result_class=result_class
    )


# history page
@app.route("/history")
def history():
    conn = sqlite3.connect('phishing.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM urls")
    rows = cursor.fetchall()

    conn.close()

    # raw data ko clean format mei convert karna
    data = []
    for row in rows:
        url = row[1]
        result = row[2]

        result_class = "safe" if result.lower() == "safe" else "phishing"

        data.append({
            "url": url,
            "result": result,
            "result_class": result_class
        })

    return render_template("history.html", data=data)


# app run
if __name__ == "__main__":
    init_db()  # database create
    print("Database created")
    app.run(debug=True)