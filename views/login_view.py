# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################
import json

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget, QMessageBox)

from controllers.login_controller import APIAuthClient
from models.entities import Response

class Ui_Login(object):
    def setupUi(self, Login, close_login_window):
        if not Login.objectName():
            Login.setObjectName(u"Login")

        with open('views/util/usuarios_recientes.json', 'r', encoding='utf-8') as archivo:
            self.usuarios_recientes = json.load(archivo)

        Login.setEnabled(True)
        Login.resize(1260, 646)
        self.close_login_window = close_login_window
        font = QFont()
        font.setPointSize(14)
        font.setUnderline(False)
        Login.setFont(font)
        self.verticalLayoutWidget_2 = QWidget(Login)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(340, 170, 591, 302))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_4 = QLabel(self.verticalLayoutWidget_2)
        self.label_4.setObjectName(u"label_4")
        font1 = QFont()
        font1.setFamilies([u"Segoe Script"])
        font1.setPointSize(29)
        font1.setUnderline(False)
        self.label_4.setFont(font1)
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label_4)

        self.label_5 = QLabel(self.verticalLayoutWidget_2)
        self.label_5.setObjectName(u"label_5")
        font2 = QFont()
        font2.setPointSize(12)
        font2.setUnderline(False)
        self.label_5.setFont(font2)
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label_5)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.logo_img = QLabel(self.verticalLayoutWidget_2)
        self.logo_img.setObjectName(u"logo_img")
        self.logo_img.setEnabled(True)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.logo_img.sizePolicy().hasHeightForWidth())
        self.logo_img.setSizePolicy(sizePolicy)
        self.logo_img.setMaximumSize(QSize(220, 150))
        self.logo_img.setPixmap(QPixmap(u"resources/icons/iconoMB.png"))
        self.logo_img.setScaledContents(True)
        self.logo_img.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.logo_img.setWordWrap(False)
        self.logo_img.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)

        self.horizontalLayout_2.addWidget(self.logo_img)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.verticalLayoutWidget_2)
        self.label.setObjectName(u"label")
        font3 = QFont()
        font3.setPointSize(22)
        font3.setUnderline(False)
        self.label.setFont(font3)

        self.verticalLayout.addWidget(self.label)

        self.label_2 = QLabel(self.verticalLayoutWidget_2)
        self.label_2.setObjectName(u"label_2")
        font4 = QFont()
        font4.setPointSize(9)
        font4.setUnderline(False)
        self.label_2.setFont(font4)

        self.verticalLayout.addWidget(self.label_2)

        self.user_selector = QComboBox(self.verticalLayoutWidget_2)
        self.user_selector.addItems(self.usuarios_recientes['users'])
        self.user_selector.setEditable(True)
        self.user_selector.setObjectName(u"user_selector")

        self.verticalLayout.addWidget(self.user_selector)

        self.label_3 = QLabel(self.verticalLayoutWidget_2)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font4)

        self.verticalLayout.addWidget(self.label_3)

        self.password_line = QLineEdit(self.verticalLayoutWidget_2)
        self.password_line.setObjectName(u"password_line")
        self.password_line.setEnabled(True)
        font5 = QFont()
        font5.setPointSize(14)
        font5.setUnderline(False)
        font5.setStrikeOut(False)
        self.password_line.setFont(font5)
        self.password_line.setEchoMode(QLineEdit.EchoMode.Password)

        self.verticalLayout.addWidget(self.password_line)

        self.login_button = QPushButton(self.verticalLayoutWidget_2)
        self.login_button.setObjectName(u"login_button")
        self.login_button.clicked.connect(self.login_action)

        self.verticalLayout.addWidget(self.login_button)


        self.horizontalLayout_2.addLayout(self.verticalLayout)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)


        self.retranslateUi(Login)

        QMetaObject.connectSlotsByName(Login)
    # setupUi
    
    def __update_recent_users(self):
        with open("views/util/usuarios_recientes.json", "r", encoding="utf-8") as archivo:
            recent_users = json.load(archivo)

        if not self.jwt.user.username in recent_users["users"]:
            users = recent_users["users"]
            users.insert(0,self.jwt.user.username)
            recent_users["users"] = users
            recent_users["last"] = self.jwt.user.username

            with open("views/util/usuarios_recientes.json", "w", encoding="utf-8") as archivo:
                json.dump(recent_users, archivo, indent=4)


    def login_action(self):
        username = self.user_selector.currentText()
        password = self.password_line.text()
        response = APIAuthClient.login(username, password)

        if response.status_code == 200:
            self.jwt = response.jwt
            self.__update_recent_users()
            self.close_login_window(self.jwt)
        elif response.status_code == 401:
            QMessageBox.information(self.login_button, "Error de autenticación", response.message)
        else:
            QMessageBox.critical(self.login_button, "Error grave", response.message)


    def retranslateUi(self, Login):
        Login.setWindowTitle(QCoreApplication.translate("Login", u"Login", None))
        self.label_4.setText(QCoreApplication.translate("Login", u"Martina Bonita", None))
        self.label_5.setText(QCoreApplication.translate("Login", u" Administrador de ventas", None))
        self.logo_img.setText("")
        self.label.setText(QCoreApplication.translate("Login", u"Iniciar sesi\u00f3n", None))
        self.label_2.setText(QCoreApplication.translate("Login", u"Nombre de usuario", None))
        self.label_3.setText(QCoreApplication.translate("Login", u"Contrase\u00f1a", None))
        self.login_button.setText(QCoreApplication.translate("Login", u"Iniciar Sesi\u00f3n", None))
    # retranslateUi

