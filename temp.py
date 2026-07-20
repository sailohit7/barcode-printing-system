from printer.printer_detector import PrinterDetector

printers = PrinterDetector.get_printers()

for printer in printers:
    print(printer)