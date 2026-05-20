import win32print


class PrinterManager:

    def get_printers(self):
        printers = []
        for p in win32print.EnumPrinters(2):
            printers.append(p[2])
        return printers

    def get_default(self):
        return win32print.GetDefaultPrinter()

    def check_status(self, printer_name):
        try:
            handle = win32print.OpenPrinter(printer_name)
            info = win32print.GetPrinter(handle, 2)
            status = info["Status"]
            win32print.ClosePrinter(handle)

            if status == 0:
                return "Ready ✅"
            else:
                return f"Issue ⚠ ({status})"

        except Exception as e:
            return f"Error ❌ {e}"