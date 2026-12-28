from PyQt6.QtWidgets import QPushButton

class Button(QPushButton):
    """A custom button widget."""

    def __init__(self, text: str = "", function : callable = None, parent=None):
        super().__init__(text, parent)
        if function:
            self.clicked.connect(function)
