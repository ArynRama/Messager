from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QCoreApplication, QStandardPaths
from pages.Login import LoginWindow
from pages.MainWindow import MainWindow
from pathlib import Path
from pages.Test import TestWindow
import sys, argparse




QCoreApplication.setOrganizationName("ArynSoft")
QCoreApplication.setApplicationName("Messenger")

data_path = Path(
    QStandardPaths.writableLocation(
        QStandardPaths.StandardLocation.AppLocalDataLocation
    )   
)

(data_path / "attachments" / "images").mkdir(parents=True, exist_ok=True)
(data_path / "attachments" / "documents").mkdir(parents=True, exist_ok=True)
(data_path / "attachments" / "audio").mkdir(parents=True, exist_ok=True)
(data_path / "profile_pictures").mkdir(parents=True, exist_ok=True)
(data_path / "cache").mkdir(parents=True, exist_ok=True)
(data_path / "logs").mkdir(parents=True, exist_ok=True)

database_path = data_path / "messenger.db"




parser = argparse.ArgumentParser(description="Messenger Application")
parser.add_argument("--secret", help="The secret key for the application.", required=False, type=str)
parser.add_argument("--NoGUI", help="Do not display the GUI.", required=False, action="store_true")
parser.add_argument("--test", help="Run the test window.", required=False, action="store_true")

args = parser.parse_args()





if not args.NoGUI:
    app = QApplication(sys.argv)

    if args.secret:
        window = MainWindow(args.secret)
    else:
        window = LoginWindow(True)
    window.show()

    app.exec()

if args.test:
    app = QApplication(sys.argv)

    window = TestWindow()
    window.show()

    app.exec()