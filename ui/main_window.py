# 🔽 YOUR IMPORTS (UNCHANGED)
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QPushButton, QLabel, QStackedWidget, QToolBar,
    QComboBox, QInputDialog, QLineEdit, QTableWidget, QTableWidgetItem
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Barcode Printing System")
        self.resize(1200, 800)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        # =======================
        # SIDEBAR
        # =======================
        sidebar = QVBoxLayout()

        self.btn_dashboard = QPushButton("Dashboard")
        self.btn_designer = QPushButton("Label Designer")

        sidebar.addWidget(self.btn_dashboard)
        sidebar.addWidget(self.btn_designer)
        sidebar.addStretch()

        # =======================
        # STACK
        # =======================
        self.stack = QStackedWidget()

        self.dashboard = self.build_dashboard()
        self.designer = self.build_designer()

        # ✅ ADDED
        self.mapping_screen = self.build_mapping_screen()

        self.stack.addWidget(self.dashboard)
        self.stack.addWidget(self.designer)
        self.stack.addWidget(self.mapping_screen)

        # ✅ ADDED PRINT SCREEN
        self.print_screen = self.build_print_screen()
        self.stack.addWidget(self.print_screen)

        main_layout.addLayout(sidebar, 1)
        main_layout.addWidget(self.stack, 4)

        self.init_toolbar()

        self.btn_dashboard.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        self.btn_designer.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        try:
            self.load_default_template()
        except:
            pass

    # =======================
    # DASHBOARD (UNCHANGED)
    # =======================
    def build_dashboard(self):
        w = QWidget()
        layout = QVBoxLayout(w)

        self.fields_config = ["name", "sku", "price", "qty"]

        self.table = QTableWidget()

        control_layout = QHBoxLayout()

        btn_add_field = QPushButton("Add Field")
        btn_remove_field = QPushButton("Remove Field")

        control_layout.addWidget(btn_add_field)
        control_layout.addWidget(btn_remove_field)
        control_layout.addStretch()

        self.form_layout = QHBoxLayout()
        self.inputs = {}

        self.build_form()

        btn_add = QPushButton("Add Entry")
        btn_save = QPushButton("Save History")

        layout.addLayout(control_layout)
        layout.addLayout(self.form_layout)
        layout.addWidget(btn_add)
        layout.addWidget(self.table)
        layout.addWidget(btn_save)

        # ✅ ADDED NEXT BUTTON
        btn_next = QPushButton("Next → Mapping")
        layout.addWidget(btn_next)

        btn_add_field.clicked.connect(self.add_field)
        btn_remove_field.clicked.connect(self.remove_field)
        btn_add.clicked.connect(self.add_entry)
        btn_save.clicked.connect(self.save_history)
        btn_next.clicked.connect(self.goto_mapping)

        self.load_history()

        return w

    # =======================
    # FORM BUILDER (UNCHANGED)
    # =======================
    def build_form(self):
        while self.form_layout.count():
            item = self.form_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        self.inputs.clear()

        for field in self.fields_config:
            box = QVBoxLayout()
            label = QLabel(field.upper())
            input_box = QLineEdit()

            self.inputs[field] = input_box

            box.addWidget(label)
            box.addWidget(input_box)

            self.form_layout.addLayout(box)

        self.table.setColumnCount(len(self.fields_config))
        self.table.setHorizontalHeaderLabels(self.fields_config)

    def add_field(self):
        name, ok = QInputDialog.getText(self, "Add Field", "Field name:")
        if ok and name:
            self.fields_config.append(name)
            self.build_form()

    def remove_field(self):
        if not self.fields_config:
            return
        self.fields_config.pop()
        self.build_form()

    def add_entry(self):
        row = self.table.rowCount()
        self.table.insertRow(row)

        for col, field in enumerate(self.fields_config):
            value = self.inputs[field].text()
            self.table.setItem(row, col, QTableWidgetItem(value))

        for inp in self.inputs.values():
            inp.clear()

    # =======================
    # HISTORY (UNCHANGED)
    # =======================
    def save_history(self):
        import json, os
        os.makedirs("data", exist_ok=True)

        data = []
        for row in range(self.table.rowCount()):
            entry = {}
            for col, field in enumerate(self.fields_config):
                item = self.table.item(row, col)
                entry[field] = item.text() if item else ""
            data.append(entry)

        with open("data/history.json", "w") as f:
            json.dump({"fields": self.fields_config, "data": data}, f, indent=4)

    def load_history(self):
        import json, os

        path = "data/history.json"
        if not os.path.exists(path):
            return

        with open(path, "r") as f:
            content = json.load(f)

        self.fields_config = content.get("fields", [])
        self.build_form()

        for entry in content.get("data", []):
            row = self.table.rowCount()
            self.table.insertRow(row)

            for col, field in enumerate(self.fields_config):
                value = entry.get(field, "")
                self.table.setItem(row, col, QTableWidgetItem(value))

    # =======================
    # MAPPING (UNCHANGED)
    # =======================
    def build_mapping_screen(self):
        w = QWidget()
        self.mapping_layout = QVBoxLayout(w)

        title = QLabel("Field Mapping")
        title.setAlignment(Qt.AlignCenter)

        btn_preview = QPushButton("Preview Label")
        btn_preview.clicked.connect(self.generate_preview)

        self.mapping_layout.addWidget(title)
        self.mapping_layout.addWidget(btn_preview)

        return w

    def goto_mapping(self):
        row = self.table.currentRow()
        if row < 0:
            print("Select a row first ❌")
            return

        self.selected_data = {}
        for col, field in enumerate(self.fields_config):
            item = self.table.item(row, col)
            self.selected_data[field] = item.text() if item else ""

        self.load_mapping_ui()
        self.stack.setCurrentWidget(self.mapping_screen)

    def load_mapping_ui(self):
        from PySide6.QtWidgets import QComboBox

        while self.mapping_layout.count() > 2:
            item = self.mapping_layout.takeAt(1)
            if item.widget():
                item.widget().deleteLater()

        self.mapping_widgets = []

        for field in self.fields_config:
            row = QHBoxLayout()
            label = QLabel(field)

            dropdown = QComboBox()
            dropdown.addItems(["None", "Text", "Barcode", "QR"])

            row.addWidget(label)
            row.addWidget(dropdown)

            self.mapping_layout.insertLayout(
                self.mapping_layout.count() - 1, row
            )

            self.mapping_widgets.append((field, dropdown))

    # =======================
    # 🔥 ONLY CHANGE HERE
    # =======================
    def generate_preview(self):
        self.canvas.clear_canvas()

        y = 20

        for field, dropdown in self.mapping_widgets:
            value = self.selected_data.get(field, "")
            choice = dropdown.currentText()

            if choice == "Text":
                item = self.canvas.add_text_direct(value)
                item.setPos(20, y)
                y += 40

            elif choice == "Barcode":
                item = self.canvas.add_barcode_direct(value)
                item.setPos(20, y)
                y += 80

            elif choice == "QR":
                item = self.canvas.add_qr_direct(value)
                item.setPos(20, y)
                y += 100

        # ✅ CHANGED NAVIGATION ONLY
        self.stack.setCurrentWidget(self.print_screen)

    # =======================
    # 🖨 PRINT SCREEN (ADDED)
    # =======================
    def build_print_screen(self):
        w = QWidget()
        layout = QVBoxLayout(w)

        title = QLabel("Print Labels")
        title.setAlignment(Qt.AlignCenter)

        self.printer_dropdown = QComboBox()
        self.printer_dropdown.addItems(["Default Printer", "Zebra", "Argox"])

        self.copies_input = QLineEdit()
        self.copies_input.setPlaceholderText("Enter number of copies")

        btn_print = QPushButton("Print")
        btn_back = QPushButton("← Back")

        layout.addWidget(title)
        layout.addWidget(self.printer_dropdown)
        layout.addWidget(self.copies_input)
        layout.addWidget(btn_print)
        layout.addWidget(btn_back)

        btn_print.clicked.connect(self.handle_print)
        btn_back.clicked.connect(lambda: self.stack.setCurrentWidget(self.designer))

        return w

    def handle_print(self):
        copies = self.copies_input.text()

        if not copies.isdigit():
            print("Invalid number of copies ❌")
            return

        print(f"Printing {copies} copies... ✅")

    # =======================
    # REST UNCHANGED
    # =======================
    def build_designer(self):
        from ui.widgets.canvas import Canvas
        from ui.widgets.fields_panel import FieldsPanel
        from ui.widgets.properties_panel import PropertiesPanel

        w = QWidget()
        main_layout = QVBoxLayout(w)

        layout = QHBoxLayout()

        self.fields = FieldsPanel()
        self.canvas = Canvas()
        self.props = PropertiesPanel()

        layout.addWidget(self.fields, 1)
        layout.addWidget(self.canvas, 3)
        layout.addWidget(self.props, 1)

        main_layout.addLayout(layout)
        return w

    def init_toolbar(self):
        toolbar = QToolBar()
        self.addToolBar(toolbar)

        save = QAction("Save Template", self)
        toolbar.addAction(save)

    def save_template(self): pass
    def load_template(self): pass
    def set_default_template(self): pass
    def load_default_template(self): pass


def run_app():
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())