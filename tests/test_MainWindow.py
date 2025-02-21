import unittest
from unittest.mock import MagicMock, patch
from PyQt5.QtWidgets import QApplication
from views.main_window import MainWindow
import sys 
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

class TestMainWindow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Initialize QApplication for PyQt5 tests
        cls.app = QApplication([])

    def setUp(self):
        # Mock the controller
        self.mock_controller = MagicMock()
        self.window = MainWindow(self.mock_controller)

    def test_on_summarize_clicked(self):
        # Mock the input text
        self.window.input_text.setPlainText("Test text")

        # Call the method
        self.window.on_summarize_clicked()

        # Assertions
        self.mock_controller.summarize_text.assert_called_once_with("Test text")

    @patch("views.main_window.SummaryWindow")
    def test_show_summary(self, mock_summary_window):
        # Call the method
        self.window.show_summary("<h3>Summary:</h3>")

        # Assertions
        mock_summary_window.assert_called_once_with("<h3>Summary:</h3>", self.mock_controller)

@patch("views.main_window.QuestionsWindow")
def test_show_questions(self, mock_questions_window):
    # Call the method
    self.window.show_questions("<h3>Questions:</h3>")

    # Assertions
    mock_questions_window.assert_called_once_with("<h3>Questions:</h3>")

    def test_show_error(self):
        # Call the method
        self.window.show_error("Test error")

        # Assertions
        self.mock_controller.show_error.assert_not_called()  # Ensure no controller interaction

if __name__ == "__main__":
    unittest.main()