import unittest
from unittest.mock import patch, MagicMock
import sys
import os
from main import main

class TestMain(unittest.TestCase):
    @patch("main.QApplication")
    @patch("main.MainWindow")
    @patch("main.TextModel")
    @patch("main.MainController")
    @patch("main.load_dotenv")
    def test_main(self, mock_load_dotenv, mock_controller, mock_model, mock_window, mock_app):
        with patch.dict(os.environ, {"API_URL": "http://mock-api.com"}):
            mock_app_instance = MagicMock()
            mock_app.return_value = mock_app_instance
            mock_window_instance = MagicMock()
            mock_window.return_value = mock_window_instance

            with self.assertRaises(SystemExit):
                main()

            mock_load_dotenv.assert_called_once()
            mock_model.assert_called_once_with("http://mock-api.com")
            mock_window.assert_called_once_with(None)
            mock_controller.assert_called_once_with(mock_model.return_value, mock_window_instance)
            mock_window_instance.controller = mock_controller.return_value
            mock_window_instance.show.assert_called_once()
            mock_app_instance.exec_.assert_called_once()

if __name__ == "__main__":
    unittest.main()