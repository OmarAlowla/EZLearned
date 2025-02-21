import unittest
from unittest.mock import patch, MagicMock
from models.text_model import TextModel
import sys 
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

class TestTextModel(unittest.TestCase):
    def setUp(self):
        self.api_url = "http://mock-api.com"
        self.model = TextModel(self.api_url)

    @patch("models.text_model.requests.post")
    def test_make_api_request_success(self, mock_post):
        # Mock the API response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"response": "Mocked response"}
        mock_post.return_value = mock_response

        # Call the method
        result = self.model._make_api_request("Test prompt")

        # Assertions
        mock_post.assert_called_once_with(
            self.api_url,
            json={
                "prompt": "Test prompt",
                "max_tokens": 9999,
                "model": "llama3",
                "stream": False,
            },
            headers={"Content-Type": "application/json"},
        )
        self.assertEqual(result, "Mocked response")

    @patch("models.text_model.requests.post")
    def test_make_api_request_failure(self, mock_post):
        # Mock the API to raise an exception
        mock_post.side_effect = Exception("API request failed")

        # Call the method and assert exception
        with self.assertRaises(Exception) as context:
            self.model._make_api_request("Test prompt")
        self.assertEqual(str(context.exception), "API request failed: API request failed")

    @patch("models.text_model.TextModel._make_api_request")
    def test_summarize_text(self, mock_make_api_request):
        # Mock the API response
        mock_make_api_request.return_value = "<h3>Summary:</h3>"

        # Call the method
        result = self.model.summarize_text("Test text")

        # Assertions
        mock_make_api_request.assert_called_once()
        self.assertEqual(result, "<h3>Summary:</h3>")

    @patch("models.text_model.TextModel._make_api_request")
    def test_generate_questions(self, mock_make_api_request):
        # Mock the API response
        mock_make_api_request.return_value = "<h3>Questions:</h3>"

        # Call the method
        result = self.model.generate_questions("Test text")

        # Assertions
        mock_make_api_request.assert_called_once()
        self.assertEqual(result, "<h3>Questions:</h3>")

if __name__ == "__main__":
    unittest.main()