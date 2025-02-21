from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QLabel, QPushButton, QScrollArea, QWidget, QSizePolicy
)
from bs4 import BeautifulSoup  # For parsing HTML
from PyQt5.QtWidgets import QMessageBox
class QuestionsWindow(QDialog):
    def __init__(self, questions_html):
        super().__init__()
        self.setWindowTitle("Questions")
        self.setGeometry(150, 150, 1100, 400)

        try:
            # Parse the questions and answers from the HTML string
            self.questions = self.parse_questions(questions_html)
            if not self.questions:
                raise Exception("No questions found in the provided HTML.")

            # Create a scroll area
            self.scroll_area = QScrollArea(self)
            self.scroll_area.setWidgetResizable(True)

            # Create a container widget for the scroll area
            self.container = QWidget()
            self.layout = QVBoxLayout(self.container)

            # Add each question and its buttons to the layout
            for index, question_data in enumerate(self.questions):
                question_text = question_data["question"]
                options = question_data["options"]

                # Create a label for the question
                question_label = QLabel(question_text, self.container)
                question_label.setWordWrap(True)
                self.layout.addWidget(question_label)

                # Create buttons for each option
                self.buttons[index] = []
                for option in options:
                    button = QPushButton(option, self.container)
                    button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
                    button.clicked.connect(
                        lambda checked, b=button, idx=index: self.on_option_clicked(b, idx)
                    )
                    self.layout.addWidget(button)
                    self.buttons[index].append(button)

            # Add a "Check Results" button
            self.check_results_button = QPushButton("Check Results", self)
            self.check_results_button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            self.check_results_button.clicked.connect(self.show_results)
            self.layout.addWidget(self.check_results_button)

            # Set the container widget as the scroll area's widget
            self.scroll_area.setWidget(self.container)

            # Create a main layout for the dialog
            main_layout = QVBoxLayout(self)
            main_layout.addWidget(self.scroll_area)
            self.setLayout(main_layout)

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load questions: {str(e)}")
            self.close()