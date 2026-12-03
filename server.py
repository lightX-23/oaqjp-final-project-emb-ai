"""Flask web server for the emotion detection application."""
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    """Render the main application page."""
    return render_template("index.html")


@app.route("/emotionDetector", methods=["POST"])
def detect_emotion():
    """Analyze submitted text and return a readable emotion summary."""
    text_to_analyze = (
        request.form.get("statement")
        or request.form.get("textToAnalyze")
        or request.json.get("textToAnalyze", "") if request.is_json else
        request.form.get("statement") or request.form.get("textToAnalyze")
    )
    text_to_analyze = (text_to_analyze or "").strip()

    if not text_to_analyze:
        return "Invalid text! Please try again!", 400

    result = emotion_detector(text_to_analyze)
    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!", 400

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
