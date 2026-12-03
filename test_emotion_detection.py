"""Unit tests for the EmotionDetection application."""
import unittest
from unittest.mock import Mock, patch

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    def setUp(self):
        self.scores = {
            "anger": 0.01,
            "disgust": 0.02,
            "fear": 0.03,
            "joy": 0.90,
            "sadness": 0.04,
        }

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_emotion_is_joy(self, mock_post):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {
            "emotion": {"predictions": [{"emotion": self.scores}]}
        }
        mock_post.return_value = response

        result = emotion_detector("I love this new technology.")

        self.assertEqual(result["dominant_emotion"], "joy")
        for emotion in ("anger", "disgust", "fear", "joy", "sadness"):
            self.assertEqual(result[emotion], self.scores[emotion])

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_bad_request_returns_none_values(self, mock_post):
        response = Mock()
        response.status_code = 400
        mock_post.return_value = response

        result = emotion_detector("invalid request")

        self.assertEqual(result, {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        })

    def test_blank_input_returns_none_values(self):
        result = emotion_detector("   ")
        self.assertIsNone(result["dominant_emotion"])
        self.assertTrue(all(result[key] is None for key in
                            ("anger", "disgust", "fear", "joy", "sadness")))


if __name__ == "__main__":
    unittest.main()
