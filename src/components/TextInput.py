from PyQt6.QtWidgets import QLineEdit

class TextInput(QLineEdit):
    """A custom text input widget."""

    def __init__(self, placeholder_text: str = "", parent=None):
        super().__init__(parent)
        self.setPlaceholderText(placeholder_text)