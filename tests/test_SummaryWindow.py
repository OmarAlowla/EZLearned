import unittest
from unittest.mock import MagicMock
from PyQt5.QtWidgets import QApplication
from views.summary_window import SummaryWindow

class TestSummaryWindow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication([])

    def setUp(self):
        self.mock_controller = MagicMock()
        self.summary = "<h3>Summary:</h3>"
        self.window = SummaryWindow(self.summary, self.mock_controller)

    def test_format_summary(self):
        formatted_summary = self.window.format_summary(self.summary)
        self.assertIn("<h3>Summary:</h3>", formatted_summary)

    def test_on_generate_questions_clicked(self):
        self.window.on_generate_questions_clicked()
        self.mock_controller.generate_questions.assert_called_once_with(self.summary)

if __name__ == "__main__":
    unittest.main()