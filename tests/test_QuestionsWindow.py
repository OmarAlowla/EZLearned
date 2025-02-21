import unittest
from unittest.mock import MagicMock, patch
from PyQt5.QtWidgets import QApplication
from views.questions_window import QuestionsWindow
import sys 
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
class TestQuestionsWindow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Initialize QApplication for PyQt5 tests
        cls.app = QApplication([])

    def setUp(self):
        # Mock HTML input
        self.questions_html = """
        <div>
            <p><b>Question 1:</b> What is Python?</p>
            <br><button class='option correct'>A) Language</button>
            <br><button class='option'>B) Snake</button>
        </div>
        """
        self.window = QuestionsWindow(self.questions_html)

    def test_parse_questions(self):
        # Call the method
        questions = self.window.parse_questions(self.questions_html)

        # Assertions
        self.assertEqual(len(questions), 1)
        self.assertEqual(questions[0]["question"], "Question 1: What is Python?")
        self.assertEqual(questions[0]["options"], ["A) Language", "B) Snake"])
        self.assertEqual(questions[0]["correct_answer"], "A) Language")

    @patch("views.questions_window.ResultsWindow")
    def test_show_results(self, mock_results_window):
        # Simulate user answers
        self.window.user_answers = {0: "A) Language"}

        # Call the method
        self.window.show_results()

        # Assertions
        mock_results_window.assert_called_once_with(1, 0, self.window)

if __name__ == "__main__":
    unittest.main()