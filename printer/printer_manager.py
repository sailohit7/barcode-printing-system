# printer/printer_manager.py

from printer.printer_utils import list_printers, get_default_printer
from printer.raw_printer import send_raw


class PrinterManager:

    def __init__(self):

        self.available_printers = list_printers()

        try:
            self.default_printer = get_default_printer()
        except:
            self.default_printer = None

    # --------------------------------
    # List all printers
    # --------------------------------
    def get_printers(self):

        return self.available_printers

    # --------------------------------
    # Get default printer
    # --------------------------------
    def get_default(self):

        return self.default_printer

    # --------------------------------
    # Set default printer
    # --------------------------------
    def set_default(self, printer_name):

        if printer_name not in self.available_printers:

            raise ValueError("Printer not found")

        self.default_printer = printer_name

    # --------------------------------
    # Send print job
    # --------------------------------
    def print_label(self, label_cmd, printer_name=None):

        if printer_name is None:

            printer_name = self.default_printer

        if printer_name is None:

            raise ValueError("No printer selected")

        send_raw(label_cmd, printer_name)

    # --------------------------------
    # Test printer
    # --------------------------------
    def test_printer(self, printer_name=None):

        if printer_name is None:

            printer_name = self.default_printer

        test_label = """
SIZE 60 mm,40 mm
GAP 2 mm,0
CLS
TEXT 20,20,"0",0,1,1,"PRINTER TEST"
BARCODE 20,60,"128",80,1,0,2,2,"TEST123"
PRINT 1
"""

        send_raw(test_label, printer_name)