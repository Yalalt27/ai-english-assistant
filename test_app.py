import unittest
from unittest.mock import patch
from types import SimpleNamespace
from app import app


class TestEnglishAssistant(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_invalid_mode(self):
        response = self.client.post("/", data={
            "mode": "invalid",
            "user_text": "Hello"
        })
        self.assertIn(b"Invalid learning mode", response.data)

    def test_long_input(self):
        response = self.client.post("/", data={
            "mode": "grammar",
            "user_text": "a" * 3001
        })
        self.assertIn(
            b"Please enter fewer than 3001 characters",
            response.data
        )

    @patch("app.generate_ai_response")
    def test_api_error(self, mock_ai):
        mock_ai.side_effect = Exception("Simulated API error")

        response = self.client.post("/", data={
            "mode": "grammar",
            "user_text": "Hello"
        })

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"AI service is unavailable", response.data)

    @patch("app.client.models.generate_content")
    def test_html_security(self, mock_ai):
        mock_ai.return_value = SimpleNamespace(
            text='<script>alert("test")</script><b>Hello</b>'
        )

        response = self.client.post("/", data={
            "mode": "grammar",
            "user_text": "Hello"
        })

        self.assertNotIn(b"<script>", response.data)
        self.assertIn(b"Hello", response.data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
