import unittest
from unittest.mock import MagicMock
from controllers.main_controller import MainController
import sys 
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


class TestMainController(unittest.TestCase):
    
    def setUp(self):
        # Mock the model and view
        self.mock_model = MagicMock()
        self.mock_view = MagicMock()
        self.controller = MainController(self.mock_model, self.mock_view)

    def test_summarize_text_success(self):
        # Mock the model's summarize_text method
        self.mock_model.summarize_text.return_value = "Mocked summary"

        # Call the method
        self.controller.summarize_text("Test text")

        # Assertions
        self.mock_model.summarize_text.assert_called_once_with("Test text")
        self.mock_view.show_summary.assert_called_once_with("Mocked summary")
        self.mock_view.show_error.assert_not_called()

    def test_summarize_text_failure(self):
        # Mock the model to raise an exception
        self.mock_model.summarize_text.side_effect = Exception("API error")

        # Call the method
        self.controller.summarize_text("Test text")

        # Assertions
        self.mock_model.summarize_text.assert_called_once_with("Test text")
        self.mock_view.show_summary.assert_not_called()
        self.mock_view.show_error.assert_called_once_with("API error")

    def test_generate_questions_success(self):
        # Mock the model's generate_questions method
        self.mock_model.generate_questions.return_value = "Mocked questions"

        # Call the method
        self.controller.generate_questions("Test text")

        # Assertions
        self.mock_model.generate_questions.assert_called_once_with("Test text")
        self.mock_view.show_questions.assert_called_once_with("Mocked questions")
        self.mock_view.show_error.assert_not_called()

    def test_generate_questions_failure(self):
        # Mock the model to raise an exception
        self.mock_model.generate_questions.side_effect = Exception("API error")

        # Call the method
        self.controller.generate_questions("Test text")

        # Assertions
        self.mock_model.generate_questions.assert_called_once_with("Test text")
        self.mock_view.show_questions.assert_not_called()
        self.mock_view.show_error.assert_called_once_with("API error")

if __name__ == "__main__":
    unittest.main()