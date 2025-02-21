import unittest
from unittest.mock import MagicMock
from controllers.main_controller import MainController

class TestMainController(unittest.TestCase):
    def setUp(self):
        self.mock_model = MagicMock()
        self.mock_view = MagicMock()
        self.controller = MainController(self.mock_model, self.mock_view)

    def test_summarize_text_success(self):
        self.mock_model.summarize_text.return_value = "Mocked summary"
        self.controller.summarize_text("Test text")
        self.mock_model.summarize_text.assert_called_once_with("Test text")
        self.mock_view.show_summary.assert_called_once_with("Mocked summary")
        self.mock_view.show_error.assert_not_called()

    def test_summarize_text_failure(self):
        self.mock_model.summarize_text.side_effect = Exception("API error")
        self.controller.summarize_text("Test text")
        self.mock_model.summarize_text.assert_called_once_with("Test text")
        self.mock_view.show_summary.assert_not_called()
        self.mock_view.show_error.assert_called_once_with("Failed to summarize text: API error")

    def test_generate_questions_success(self):
        self.mock_model.generate_questions.return_value = "Mocked questions"
        self.controller.generate_questions("Test text")
        self.mock_model.generate_questions.assert_called_once_with("Test text")
        self.mock_view.show_questions.assert_called_once_with("Mocked questions")
        self.mock_view.show_error.assert_not_called()

    def test_generate_questions_failure(self):
        self.mock_model.generate_questions.side_effect = Exception("API error")
        self.controller.generate_questions("Test text")
        self.mock_model.generate_questions.assert_called_once_with("Test text")
        self.mock_view.show_questions.assert_not_called()
        self.mock_view.show_error.assert_called_once_with("Failed to generate questions: API error")

if __name__ == "__main__":
    unittest.main()