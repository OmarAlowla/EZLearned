import os
import unittest
from models.text_model import TextModel

class TestTextModel(unittest.TestCase):
    def test_summarize_text(self):
        model = TextModel(os.getenv("API_URL") )
        summary = model.summarize_text("Sample text")
        self.assertIn("<h3>Summary:</h3>", summary)