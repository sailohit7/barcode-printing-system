from PySide6.QtWidgets import (
    QGraphicsView,
    QGraphicsScene,
    QGraphicsTextItem,
    QGraphicsRectItem,
    QGraphicsItem
)
from PySide6.QtGui import QBrush, QColor, QFont
from PySide6.QtCore import Qt


class Canvas(QGraphicsView):
    def __init__(self):
        super().__init__()

        self.scene = QGraphicsScene()
        self.setScene(self.scene)

        # Label background
        self.label_rect = QGraphicsRectItem(0, 0, 400, 250)
        self.label_rect.setBrush(QBrush(QColor("white")))
        self.scene.addItem(self.label_rect)

    # =========================
    # NORMAL ADD (BUTTON)
    # =========================
    def add_text(self):
        item = QGraphicsTextItem("Double click to edit")

        item.setDefaultTextColor(QColor("black"))

        font = QFont()
        font.setPointSize(10)
        item.setFont(font)

        item.setFlags(
            QGraphicsItem.ItemIsMovable |
            QGraphicsItem.ItemIsSelectable
        )

        item.setPos(50, 50)
        self.scene.addItem(item)

    def add_barcode(self):
        rect = QGraphicsRectItem(0, 0, 140, 50)
        rect.setBrush(QBrush(QColor("black")))

        rect.setFlags(
            QGraphicsItem.ItemIsMovable |
            QGraphicsItem.ItemIsSelectable
        )

        rect.setPos(50, 100)
        self.scene.addItem(rect)

        text = QGraphicsTextItem("123456")
        text.setDefaultTextColor(QColor("black"))

        text.setParentItem(rect)
        text.setPos(0, 55)

    def add_qr(self):
        rect = QGraphicsRectItem(0, 0, 80, 80)
        rect.setBrush(QBrush(QColor("black")))

        rect.setFlags(
            QGraphicsItem.ItemIsMovable |
            QGraphicsItem.ItemIsSelectable
        )

        rect.setPos(200, 100)
        self.scene.addItem(rect)

        text = QGraphicsTextItem("QR")
        text.setDefaultTextColor(QColor("white"))

        text.setParentItem(rect)
        text.setPos(20, 25)

    # =========================
    # ✅ DIRECT ADD (USED BY MAPPING)
    # =========================
    def add_text_direct(self, text):
        item = QGraphicsTextItem(text)

        item.setDefaultTextColor(QColor("black"))

        font = QFont()
        font.setPointSize(10)
        item.setFont(font)

        item.setFlags(
            QGraphicsItem.ItemIsMovable |
            QGraphicsItem.ItemIsSelectable
        )

        self.scene.addItem(item)
        return item

    def add_barcode_direct(self, value):
     import barcode
     from barcode.writer import ImageWriter
     from PySide6.QtGui import QPixmap
     from PySide6.QtWidgets import QGraphicsPixmapItem

     code128 = barcode.get("code128", value, writer=ImageWriter())
     filename = "temp_barcode"
     code128.save(filename)

     pixmap = QPixmap(f"{filename}.png")

     item = QGraphicsPixmapItem(pixmap)
     item.setFlags(
        QGraphicsItem.ItemIsMovable |
        QGraphicsItem.ItemIsSelectable
    )

     self.scene.addItem(item)
     return item

    def add_qr_direct(self, value):
     import qrcode
     from PySide6.QtGui import QPixmap
     from PySide6.QtWidgets import QGraphicsPixmapItem

     img = qrcode.make(value)
     img.save("temp_qr.png")

     pixmap = QPixmap("temp_qr.png")

     item = QGraphicsPixmapItem(pixmap)
     item.setFlags(
        QGraphicsItem.ItemIsMovable |
        QGraphicsItem.ItemIsSelectable
    )

     self.scene.addItem(item)
     return item

    # =========================
    # SELECTION + POSITION
    # =========================
    def get_selected_item(self):
        items = self.scene.selectedItems()
        return items[0] if items else None

    def set_position(self, x, y):
        item = self.get_selected_item()
        if item:
            item.setPos(x, y)

    def get_position(self):
        item = self.get_selected_item()
        if item:
            pos = item.pos()
            return int(pos.x()), int(pos.y())
        return None, None

    # =========================
    # CLEAR CANVAS
    # =========================
    def clear_canvas(self):
        self.scene.clear()

        # redraw label
        self.label_rect = QGraphicsRectItem(0, 0, 400, 250)
        self.label_rect.setBrush(QBrush(QColor("white")))
        self.scene.addItem(self.label_rect)

    # =========================
    # LABEL SIZE
    # =========================
    def set_label_size(self, w, h):
        self.label_rect.setRect(0, 0, w, h)