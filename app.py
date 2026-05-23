from flask import Flask, request, jsonify
from textblob import TextBlob

app = Flask(__name__)

@app.route("/")
def home():
    return "AI Sentiment Analysis API Running"

# ✅ FIXED (WORKS IN BROWSER)
@app.route("/sentiment")
def sentiment():

    text = request.args.get("text")

    if not text:
        return jsonify({"error": "Please add text"}), 400

    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        label = "Positive"
    elif polarity < 0:
        label = "Negative"
    else:
        label = "Neutral"

    return jsonify({
        "text": text,
        "sentiment": label,
        "score": polarity
    })

if __name__ == "__main__":
    app.run(debug=True)