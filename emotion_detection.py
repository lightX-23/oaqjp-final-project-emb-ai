"""Emotion detection using the IBM Watson NLP service."""
import requests

NLP_URL = (
    "https://sn-watson-emotion.labs.skills.network/"
    "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
MODEL_ID = "emotion_aggregated-workflow_lang_en_stock"
EMOTION_KEYS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return emotion scores and the dominant emotion for the supplied text."""
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    headers = {
        "grpc-metadata-mm-model-id": MODEL_ID,
        "Content-Type": "application/json",
    }
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(NLP_URL, json=payload, headers=headers, timeout=30)

    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    response.raise_for_status()
    data = response.json()
    scores = data["emotion"]["predictions"][0]["emotion"]
    result = {key: scores.get(key) for key in EMOTION_KEYS}
    available_scores = {
        key: value for key, value in result.items() if isinstance(value, (int, float))
    }
    result["dominant_emotion"] = (
        max(available_scores, key=available_scores.get) if available_scores else None
    )
    return result
