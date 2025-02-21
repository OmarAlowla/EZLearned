import sys
import os
from PyQt5.QtWidgets import QApplication, QMessageBox
from dotenv import load_dotenv
from models.text_model import TextModel
from controllers.main_controller import MainController
from views.main_window import MainWindow

def load_stylesheet(file_path):
    try:
        with open(file_path, "r") as file:
            return file.read()
    except Exception as e:
        QMessageBox.critical(None, "Error", f"Failed to load stylesheet: {str(e)}")
        return ""

def main():
    try:
        load_dotenv()
        api_url = os.getenv("API_URL")
        if not api_url:
            raise Exception("API_URL environment variable is not set.")

        app = QApplication(sys.argv)

        # Load the CSS file and apply the styles
        stylesheet = load_stylesheet("styles/style.css")
        app.setStyleSheet(stylesheet)

        # Initialize model, view, and controller
        model = TextModel(api_url)
        view = MainWindow(None)
        controller = MainController(model, view)
        view.controller = controller

        # Show the main window
        view.show()

        # Run the application
        sys.exit(app.exec_())
    except Exception as e:
        QMessageBox.critical(None, "Error", f"Application failed to start: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()