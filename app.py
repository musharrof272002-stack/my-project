from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# Update this URI if your MongoDB runs elsewhere.
MONGO_URI = "mongodb://localhost:27017/"
client = MongoClient(MONGO_URI)
db = client["simple_web_db"]
records_collection = db["records"]


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        note = request.form.get("note", "").strip()

        if name and email:
            records_collection.insert_one(
                {
                    "name": name,
                    "email": email,
                    "note": note,
                }
            )

        return redirect(url_for("index"))

    records = list(records_collection.find().sort("_id", -1).limit(20))
    return render_template("index.html", records=records)


if __name__ == "__main__":
    app.run(debug=True)
