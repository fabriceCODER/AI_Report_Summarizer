import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QTextEdit, QLabel, QFileDialog, QMessageBox
)
from modules.file_parser import extract_text
from modules.summarizer import summarize_text
from modules.settings import get_api_key

class ReportSummarizer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Business Report Summarizer")
        self.resize(800, 600)

        layout = QVBoxLayout()

        self.info_label = QLabel("Load a PDF, Word, or Excel file to summarize:")
        self.text_area = QTextEdit()
        self.text_area.setPlaceholderText("Extracted text will appear here...")
        self.text_area.setReadOnly(True)

        self.btn_load = QPushButton("📂 Load File")
        self.btn_summarize = QPushButton("🧠 Summarize")
        self.btn_summarize.setEnabled(False)

        self.btn_load.clicked.connect(self.load_file)
        self.btn_summarize.clicked.connect(self.summarize)

        layout.addWidget(self.info_label)
        layout.addWidget(self.text_area)
        layout.addWidget(self.btn_load)
        layout.addWidget(self.btn_summarize)

        self.setLayout(layout)

        self.extracted_text = ""

    def load_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Report", "", "Documents (*.pdf *.docx *.xlsx)"
        )
        if file_path:
            self.info_label.setText(f"Loaded: {os.path.basename(file_path)}")
            try:
                self.extracted_text = extract_text(file_path)
                self.text_area.setPlainText(self.extracted_text[:10000])  # limit preview
                self.btn_summarize.setEnabled(True)
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to read file:\n{e}")

    def summarize(self):
        if not self.extracted_text:
            QMessageBox.warning(self, "No Text", "Please load a file first.")
            return

        api_key = get_api_key()
        if not api_key:
            QMessageBox.warning(self, "API Key Missing", "Add your OpenAI API key in settings.py")
            return

        self.text_area.setPlainText("Summarizing... Please wait...")
        try:
            summary = summarize_text(self.extracted_text, api_key)
            self.text_area.setPlainText(summary)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to summarize:\n{e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ReportSummarizer()
    window.show()
    sys.exit(app.exec())
