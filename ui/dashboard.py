from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel
)
from PySide6.QtCore import Qt


class Dashboard(QWidget):

    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window

        layout = QVBoxLayout()

        title = QLabel("Barcode Printing System")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 28px; font-weight: bold;")

        layout.addWidget(title)

        # Buttons
        btn_print = QPushButton("Print Label")
        btn_batch = QPushButton("Batch Print")
        btn_designer = QPushButton("Label Designer")
        btn_printer = QPushButton("Printer Settings")
        btn_next = QPushButton("Next → Map to Label")
        layout.addWidget(btn_next)
        btn_next.clicked.connect(self.goto_mapping)

        # Style
        buttons = [btn_print, btn_batch, btn_designer, btn_printer]

        for btn in buttons:
            btn.setFixedHeight(50)
            btn.setStyleSheet("font-size: 16px;")
            layout.addWidget(btn)

        self.setLayout(layout)

        btn_designer.clicked.connect(self.main_window.show_label_designer)