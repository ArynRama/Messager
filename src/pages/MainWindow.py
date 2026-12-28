from PyQt6.QtWidgets import QLineEdit, QMainWindow, QPushButton, QVBoxLayout, QListWidget, QWidget

class MainWindow(QMainWindow):
    """Main window of the application."""

    def __init__(self, secret_key : str | None = None):
        super().__init__()
        self.secret_key = secret_key
        self.setWindowTitle(f"Messenger | {secret_key if secret_key else 'Not Logged In.'}")
        self.setMinimumSize(800,600)

        layout = QVBoxLayout()

        layout.addWidget(QListWidget())

        layout.addWidget(QLineEdit())
        layout.addWidget(QPushButton("Send"))

        widget = QWidget()
        widget.setLayout(layout)

        self.setCentralWidget(widget)