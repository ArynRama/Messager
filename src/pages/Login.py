import PyQt6.QtWidgets as widgets

from components.TextInput import TextInput
from components.Button import Button

class LoginWindow(widgets.QMainWindow):
    """Login window of the application."""

    def __init__(self, test : bool = False):
        super().__init__()
        self.setWindowTitle("Login")
        self.setMinimumSize(400,300)


        widget = widgets.QWidget()
        layout = widgets.QVBoxLayout()

        #Delete when done testing, this is just for testing purposes
        if test:
            layout.addWidget(widgets.QLabel("Test Mode Enabled"))

            secret_key_input = TextInput(placeholder_text="Secret Key")
            layout.addWidget(secret_key_input)
            layout.addWidget(Button(text="Test Login", function= lambda: self.test_login_button_clicked(secret_key_input)))
        else:
            username_input = TextInput(placeholder_text="Username")
            layout.addWidget(username_input)
            password_input = TextInput(placeholder_text="Password")
            layout.addWidget(password_input)

            layout.addWidget(widgets.QLabel("Don't have an account?"))
            layout.addWidget(Button(text="Sign Up"))
            layout.addWidget(Button(text="Login", function= lambda: self.login_button_clicked(username_input, password_input)))
            layout.addWidget(Button(text="Forgot Password"))

        widget.setLayout(layout)
        self.setCentralWidget(widget)

    # Delete when done testing, this is just for testing purposes
    def test_login_button_clicked(self, secret_key_input):
        print(secret_key_input.text())

    def login_button_clicked(self, username_input, password_input):
        print(username_input.text())
        print(password_input.text())