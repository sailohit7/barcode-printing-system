from printer.printer_detector import PrinterDetector
from printer.printer_status import PrinterStatus

printers = PrinterDetector.get_printers()

if not printers:
    print("No printers found.")
else:
    for printer in printers:

        info = PrinterStatus.get_status(printer["name"])

        print("--------------------------------")
        print("Printer :", printer["name"])
        print("Default :", printer["default"])
        print("Driver  :", info["driver"])
        print("Port    :", info["port"])
        print("Online  :", info["online"])