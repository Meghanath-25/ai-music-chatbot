from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

json_path = os.path.join(os.getcwd(), "music_data.json")

with open(json_path, "r", encoding="utf-8") as f:
    music_data = json.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_songs", methods=["POST"])
def get_songs():
    user_input = request.json["mood"].lower()

    language = "telugu" if "telugu" in user_input else "english"

    for mood in music_data[language]:
        if mood in user_input:
            return jsonify(music_data[language][mood])

    return jsonify([])
    
if __name__ == "__main__":
    app.run(debug=True)
