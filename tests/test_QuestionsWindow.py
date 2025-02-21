import unittest
from unittest.mock import MagicMock, patch
from PyQt5.QtWidgets import QApplication
from views.questions_window import QuestionsWindow, ResultsWindow

class TestQuestionsWindow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication([])

    def setUp(self):
        self.questions_html = """
        <div>
            <p><b>Question 1:</b> What is Python?</p>
            <br><button class='option correct'>A) Language</button>
            <br><button class='option'>B) Snake</button>
        </div>
        """
        self.window = QuestionsWindow(self.questions_html)

    def test_parse_questions(self):
        questions = self.window.parse_questions(self.questions_html)
        self.assertEqual(len(questions), 1)
        self.assertEqual(questions[0]["question"], "Question 1: What is Python?")

    @patch("views.questions_window.ResultsWindow")
    def test_show_results(self, mock_results_window):
        self.window.user_answers = {0: "A) Language"}
        self.window.show_results()
        mock_results_window.assert_called_once_with(1, 0, self.window)

if __name__ == "__main__":
    unittest.main()