# Final project

## Project name
Final project

## Description
A Flask web application that detects emotions in English text using the IBM Watson Natural Language Processing (NLP) Emotion Predict service.

## Features
- Detects anger, disgust, fear, joy, and sadness.
- Returns the dominant emotion.
- Exposes the emotion detector as the `EmotionDetection` Python package.
- Includes unit tests.
- Handles blank input and HTTP 400 responses.
- Provides a Flask web interface.

## Setup
1. Install dependencies: `python3 -m pip install -r requirements.txt`
2. Start the application: `python3 server.py`
3. Open `http://127.0.0.1:5000` in a browser.

The Watson NLP service endpoint and model identifier are configured in `emotion_detection.py`.
