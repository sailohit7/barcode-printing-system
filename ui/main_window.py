from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QPushButton, QLabel, QStackedWidget, QToolBar,
    QComboBox, QInputDialog, QLineEdit,
    QTableWidget, QTableWidgetItem,
    QFileDialog
)

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction

import pandas as pd


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Barcode Printing System")
        self.resize(1400, 850)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        # =======================
        # SIDEBAR
        # =======================
        sidebar = QVBoxLayout()

        self.btn_dashboard = QPushButton("Dashboard")
        self.btn_designer = QPushButton("Label Designer")
        self.btn_printer = QPushButton("Printer Manager")

       # NEW
        self.btn_history = QPushButton("SQL History")
        self.btn_connection = QPushButton("Printer Connection")
        sidebar.addWidget(self.btn_connection)

        sidebar.addWidget(self.btn_dashboard)
        sidebar.addWidget(self.btn_designer)
        sidebar.addWidget(self.btn_printer)
        sidebar.addWidget(self.btn_connection)
        sidebar.addWidget(self.btn_history)   # NEW

        sidebar.addStretch()
        # =======================
        # STACK
        # =======================
        self.stack = QStackedWidget()

        self.dashboard = self.build_dashboard()
        self.designer = self.build_designer()
        self.mapping_screen = self.build_mapping_screen()
        self.print_screen = self.build_print_screen()
        self.printer_screen = self.build_printer_screen()
        self.connection_screen = self.build_connection_screen()

        # NEW
        self.history_screen = self.build_history_screen()

        self.stack.addWidget(self.dashboard)
        self.stack.addWidget(self.designer)
        self.stack.addWidget(self.mapping_screen)
        self.stack.addWidget(self.print_screen)
        self.stack.addWidget(self.printer_screen)
        self.stack.addWidget(self.connection_screen)
        self.stack.addWidget(self.history_screen)
        main_layout.addLayout(sidebar, 1)
        main_layout.addWidget(self.stack, 4)

        self.init_toolbar()

        # =======================
        # NAVIGATION
        # =======================
        self.btn_dashboard.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.dashboard)
        )

        self.btn_designer.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.designer)
        )

        self.btn_printer.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.printer_screen)
        )

        self.btn_connection.clicked.connect(
            lambda: self.stack.setCurrentWidget(
            self.connection_screen
        )
)

        self.btn_history.clicked.connect(
            lambda: self.stack.setCurrentWidget(
                   self.history_screen
            )
       )

        # =======================
        # STYLE
        # =======================
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: white;
                font-size: 14px;
            }

            QPushButton {
                background-color: #2d2d2d;
                border: 1px solid #444;
                border-radius: 6px;
                padding: 10px;
            }

            QPushButton:hover {
                background-color: #3a3a3a;
            }

            QLineEdit, QComboBox, QTableWidget {
                background-color: #2a2a2a;
                border: 1px solid #555;
                padding: 6px;
            }

            QHeaderView::section {
                background-color: #333;
                padding: 5px;
                border: 1px solid #444;
            }
        """)

    # =========================================================
    # DASHBOARD
    # =========================================================
    def build_dashboard(self):

        w = QWidget()
        layout = QVBoxLayout(w)

        self.fields_config = ["name", "sku", "price", "qty"]

        # =======================
        # TABLE
        # =======================
        self.table = QTableWidget()
        self.table.setColumnCount(len(self.fields_config))
        self.table.setHorizontalHeaderLabels(self.fields_config)

        # =======================
        # TOP CONTROLS
        # =======================
        control_layout = QHBoxLayout()

        btn_add_field = QPushButton("Add Field")
        btn_remove_field = QPushButton("Remove Field")
        btn_import_excel = QPushButton("Import Excel")

        control_layout.addWidget(btn_add_field)
        control_layout.addWidget(btn_remove_field)
        control_layout.addWidget(btn_import_excel)
        control_layout.addStretch()

        # =======================
        # FORM
        # =======================
        self.form_layout = QHBoxLayout()
        self.inputs = {}

        self.build_form()

        # =======================
        # BUTTONS
        # =======================
        btn_add = QPushButton("Add Entry")
        btn_save = QPushButton("Save History")
        btn_next = QPushButton("Next → Mapping")

        # =======================
        # ADD TO LAYOUT
        # =======================
        layout.addLayout(control_layout)
        layout.addLayout(self.form_layout)

        layout.addWidget(btn_add)
        layout.addWidget(self.table)

        layout.addWidget(btn_save)
        layout.addWidget(btn_next)

        # =======================
        # CONNECTIONS
        # =======================
        btn_add_field.clicked.connect(self.add_field)
        btn_remove_field.clicked.connect(self.remove_field)

        btn_add.clicked.connect(self.add_entry)
        btn_save.clicked.connect(self.save_history)

        btn_next.clicked.connect(self.goto_mapping)

        btn_import_excel.clicked.connect(self.import_excel)

        return w

    # =========================================================
    # BUILD FORM
    # =========================================================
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

    # =========================================================
    # IMPORT EXCEL
    # =========================================================
    def import_excel(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Excel File",
            "",
            "Excel Files (*.xlsx *.xls)"
        )

        if not file_path:
            return

        try:
            df = pd.read_excel(file_path)

            self.table.setRowCount(0)

            self.fields_config = list(df.columns)

            self.build_form()

            self.table.setColumnCount(len(df.columns))
            self.table.setHorizontalHeaderLabels(df.columns)

            for row_data in df.values.tolist():

                row = self.table.rowCount()
                self.table.insertRow(row)

                for col, value in enumerate(row_data):

                    item = QTableWidgetItem(str(value))

                    self.table.setItem(
                        row,
                        col,
                        item
                    )

            print("Excel Imported ✅")

        except Exception as e:
            print("Import Failed ❌")
            print(e)

    # =========================================================
    # FIELD CONTROLS
    # =========================================================
    def add_field(self):

        name, ok = QInputDialog.getText(
            self,
            "Add Field",
            "Field name:"
        )

        if ok and name:
            self.fields_config.append(name)
            self.build_form()

    def remove_field(self):

        if self.fields_config:
            self.fields_config.pop()
            self.build_form()

    # =========================================================
    # ENTRY
    # =========================================================
    def add_entry(self):

        row = self.table.rowCount()
        self.table.insertRow(row)

        for col, field in enumerate(self.fields_config):

            value = self.inputs[field].text()

            self.table.setItem(
                row,
                col,
                QTableWidgetItem(value)
            )

        for inp in self.inputs.values():
            inp.clear()

    # =========================================================
    # SAVE HISTORY
    # =========================================================
    def save_history(self):
        print("History Saved")

    # =========================================================
    # MAPPING SCREEN
    # =========================================================
    def build_mapping_screen(self):

        w = QWidget()

        self.mapping_layout = QVBoxLayout(w)

        title = QLabel("Field Mapping")
        title.setAlignment(Qt.AlignCenter)

        btn_preview = QPushButton("Preview Label")

        btn_preview.clicked.connect(
            self.generate_preview
        )

        self.mapping_layout.addWidget(title)
        self.mapping_layout.addWidget(btn_preview)

        return w

    # =========================================================
    # GOTO MAPPING
    # =========================================================
    def goto_mapping(self):

        row = self.table.currentRow()

        if row < 0:
            print("Select a row first ❌")
            return

        self.selected_data = {}

        for col, field in enumerate(self.fields_config):

            item = self.table.item(row, col)

            self.selected_data[field] = (
                item.text() if item else ""
            )

        self.load_mapping_ui()

        self.stack.setCurrentWidget(
            self.mapping_screen
        )

    # =========================================================
    # LOAD MAPPING
    # =========================================================
    def load_mapping_ui(self):

        while self.mapping_layout.count() > 2:

            item = self.mapping_layout.takeAt(1)

            if item.widget():
                item.widget().deleteLater()

        self.mapping_widgets = []

        for field in self.fields_config:

            row = QHBoxLayout()

            label = QLabel(field)

            dropdown = QComboBox()
            dropdown.addItems([
                "None",
                "Text",
                "Barcode",
                "QR"
            ])

            row.addWidget(label)
            row.addWidget(dropdown)

            self.mapping_layout.insertLayout(
                self.mapping_layout.count() - 1,
                row
            )

            self.mapping_widgets.append(
                (field, dropdown)
            )

    # =========================================================
    # GENERATE PREVIEW
    # =========================================================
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

        self.stack.setCurrentWidget(
            self.print_screen
        )

    # =========================================================
    # PRINT SCREEN
    # =========================================================
    def build_print_screen(self):

        w = QWidget()

        layout = QVBoxLayout(w)

        title = QLabel("Print Labels")
        title.setAlignment(Qt.AlignCenter)

        self.copies_input = QLineEdit()
        self.copies_input.setPlaceholderText(
            "Number of Copies"
        )

        btn_print = QPushButton("Print")
        btn_back = QPushButton("Back")

        layout.addWidget(title)
        layout.addWidget(self.copies_input)
        layout.addWidget(btn_print)
        layout.addWidget(btn_back)

        btn_print.clicked.connect(
            self.handle_print
        )

        btn_back.clicked.connect(
            lambda: self.stack.setCurrentWidget(
                self.designer
            )
        )

        return w

    # =========================================================
    # PRINT
    # =========================================================
    def handle_print(self):

     copies = self.copies_input.text()

     if not copies:
        copies = "1"

     printer_name = "Default Printer"

     if hasattr(self, "printer_list"):
        printer_name = self.printer_list.currentText()

     print(f"Printing {copies} copies...")

     try:

         from database.sql_manager import SQLManager

         db = SQLManager()

         db.save_print(
            self.selected_data,
            printer_name,
            int(copies)
        )

         print("Saved To SQL Server ✅")

     except Exception as e:

         print("SQL Error ❌")
         print(e)
    # =========================================================
    # PRINTER MANAGER
    # =========================================================
    def build_printer_screen(self):

        w = QWidget()

        layout = QVBoxLayout(w)

        title = QLabel("Printer Manager")
        title.setAlignment(Qt.AlignCenter)

        self.printer_list = QComboBox()

        self.printer_list.addItems([
            "Default Printer"
        ])

        btn_refresh = QPushButton(
            "Refresh Printers"
        )

        layout.addWidget(title)
        layout.addWidget(self.printer_list)
        layout.addWidget(btn_refresh)

        return w
        

    # =========================================================
    # DESIGNER
    # =========================================================
    def build_designer(self):

        from ui.widgets.canvas import Canvas
        from ui.widgets.fields_panel import FieldsPanel
        from ui.widgets.properties_panel import PropertiesPanel

        w = QWidget()

        layout = QHBoxLayout(w)

        self.fields = FieldsPanel()
        self.canvas = Canvas()
        self.props = PropertiesPanel()

        layout.addWidget(self.fields, 1)
        layout.addWidget(self.canvas, 3)
        layout.addWidget(self.props, 1) 

        self.fields.btn_text.clicked.connect(
            self.canvas.add_text
        )

        self.fields.btn_barcode.clicked.connect(
            self.canvas.add_barcode
        )

        self.fields.btn_qr.clicked.connect(
            self.canvas.add_qr
        )

        self.props.apply_btn.clicked.connect(
            self.update_position
        )

        self.canvas.scene.selectionChanged.connect(
            self.update_properties
        )

        return w

    # =========================================================
    # POSITION
    # =========================================================
    def update_position(self):

        try:

            x = int(self.props.x_input.text())
            y = int(self.props.y_input.text())

            self.canvas.set_position(x, y)

        except:
            print("Invalid Position")

    def update_properties(self):

        x, y = self.canvas.get_position()

        if x is not None:

            self.props.x_input.setText(str(x))
            self.props.y_input.setText(str(y))
    

    def build_history_screen(self):

      w = QWidget()

      layout = QVBoxLayout(w)

      title = QLabel("SQL Print History")
      title.setAlignment(Qt.AlignCenter)

      self.history_table = QTableWidget()

      btn_refresh = QPushButton("Refresh")

      btn_refresh.clicked.connect(
        self.load_sql_history
    )

      layout.addWidget(title)
      layout.addWidget(self.history_table)
      layout.addWidget(btn_refresh)

      return w
    

    def load_sql_history(self):

      from database.sql_manager import SQLManager

      db = SQLManager()

      rows = db.get_history()

      headers = [
        "ID",
        "ProductName",
        "SKU",
        "Price",
        "Qty",
        "Printer",
        "Copies",
        "PrintedAt"
    ]

      self.history_table.setColumnCount(
        len(headers)
    )

      self.history_table.setHorizontalHeaderLabels(
        headers
    )

      self.history_table.setRowCount(
        len(rows)
    )

      for row_idx, row_data in enumerate(rows):

        for col_idx, value in enumerate(row_data):

            self.history_table.setItem(
                row_idx,
                col_idx,
                QTableWidgetItem(str(value))
            )


    # =========================================================
    # TOOLBAR
    # =========================================================
    def init_toolbar(self):

        toolbar = QToolBar()

        self.addToolBar(toolbar)

        save = QAction("Save Template", self)

        toolbar.addAction(save)


# =========================================================
# RUN APP
# =========================================================
def run_app():

    import sys

    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    win = MainWindow()

    win.show()

    sys.exit(app.exec())