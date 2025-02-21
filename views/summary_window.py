from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QScrollArea, QWidget, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMessageBox
class SummaryWindow(QDialog):
    def __init__(self, summary, controller):
        super().__init__()
        self.setWindowTitle("Summary")
        self.setGeometry(150, 150, 500, 400)
        self.controller = controller
        self.summary = summary

        try:
            # Create a scroll area
            self.scroll_area = QScrollArea(self)
            self.scroll_area.setWidgetResizable(True)

            # Create a container widget for the scroll area
            self.container = QWidget()
            self.layout = QVBoxLayout(self.container)

            # Create a label for the summary with HTML formatting
            self.summary_label = QLabel(self.container)
            self.summary_label.setWordWrap(True)
            self.summary_label.setTextFormat(Qt.RichText)
            self.summary_label.setText(self.format_summary(summary))
            self.layout.addWidget(self.summary_label)

            # Add a "Generate Questions" button
            self.generate_questions_btn = QPushButton("Generate Questions", self.container)
            self.generate_questions_btn.clicked.connect(self.on_generate_questions_clicked)
            self.layout.addWidget(self.generate_questions_btn)

            # Set the container widget as the scroll area's widget
            self.scroll_area.setWidget(self.container)

            # Create a main layout for the dialog
            main_layout = QVBoxLayout(self)
            main_layout.addWidget(self.scroll_area)
            self.setLayout(main_layout)

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load summary: {str(e)}")
            self.close()