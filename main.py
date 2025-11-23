from PySide6.QtWidgets import QApplication, QMainWindow
from views.login_view import Ui_Login
from models.entities import JWT
from views.dashboard import Ui_MainWindow  # Suponiendo que esta es tu ventana principal
from styles.style_loader import StyleLoader


class DashboardWindow(QMainWindow):
    def __init__(self, credenciales):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self, credenciales)

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Login()
        self.ui.setupUi(self, close_login_window=self.abrir_dashboard)

    def abrir_dashboard(self, jwt:JWT):
        self.dashboard = DashboardWindow(credenciales=jwt)
        self.dashboard.show()
        self.close()


PALETTE = {
        'primario': '#9D9382',
        'secundario': '#FFC1B2',
        'acento': '#DCD7C2',
        'acento_2':'#FFF6C7',
        'fondo': '#FFDBC8',
        'texto': '#9D9382',
        'complementario_1': '#FFFFFF',
        'complementario_2': '#27AE60',
        'complementario_3': '#F39C12',
        'complementario_4': '#E74C3C',
        'complementario_5': '#3498DB',
        'gris': '#95A5A6',
        'gris_oscuro': '#7F8C8D',
        'borde': '#9D9382'
    }

if __name__ == "__main__":
    app = QApplication([])
    loader = StyleLoader('./styles/styles.qss', PALETTE)
    loader.apply_to_app(app)
    login = LoginWindow()
    login.show()
    app.exec()

