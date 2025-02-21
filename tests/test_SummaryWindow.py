import unittest
from unittest.mock import MagicMock, patch
from PyQt5.QtWidgets import QApplication
from views.summary_window import SummaryWindow
import sys 
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

class TestSummaryWindow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Initialize QApplication for PyQt5 tests
        cls.app = QApplication([])

    def setUp(self):
        # Mock the controller and summary text
        self.mock_controller = MagicMock()
        self.summary = "<h3>Summary:</h3>"
        self.window = SummaryWindow(self.summary, self.mock_controller)

    def test_format_summary(self):
        # Call the method
        formatted_summary = self.window.format_summary(self.summary)

        # Assertions
        self.assertIn("<h3>Summary:</h3>", formatted_summary)
        self.assertIn("<style>", formatted_summary)

    def test_on_generate_questions_clicked(self):
        # Call the method
        self.window.on_generate_questions_clicked()

        # Assertions
        self.mock_controller.generate_questions.assert_called_once_with(self.summary)

if __name__ == "__main__":
    unittest.main()