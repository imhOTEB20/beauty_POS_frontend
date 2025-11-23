# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'abrir_caja_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QDoubleSpinBox, QFormLayout, QLabel,
    QSizePolicy, QSpinBox, QWidget)

class Ui_abrir_caja_dialog(object):
    def setupUi(self, abrir_caja_dialog):
        if not abrir_caja_dialog.objectName():
            abrir_caja_dialog.setObjectName(u"abrir_caja_dialog")
        abrir_caja_dialog.resize(479, 190)
        self.buttonBox = QDialogButtonBox(abrir_caja_dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setGeometry(QRect(10, 150, 461, 32))
        font = QFont()
        font.setPointSize(13)
        self.buttonBox.setFont(font)
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)
        self.formLayoutWidget = QWidget(abrir_caja_dialog)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(10, 10, 461, 131))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setHorizontalSpacing(17)
        self.formLayout.setVerticalSpacing(19)
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.l_sucursal = QLabel(self.formLayoutWidget)
        self.l_sucursal.setObjectName(u"l_sucursal")
        self.l_sucursal.setMinimumSize(QSize(50, 20))
        font1 = QFont()
        font1.setPointSize(14)
        self.l_sucursal.setFont(font1)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.l_sucursal)

        self.cbox_sucursal = QComboBox(self.formLayoutWidget)
        self.cbox_sucursal.setObjectName(u"cbox_sucursal")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.cbox_sucursal)

        self.l_caja = QLabel(self.formLayoutWidget)
        self.l_caja.setObjectName(u"l_caja")
        self.l_caja.setFont(font1)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.l_caja)

        self.sbox_caja = QSpinBox(self.formLayoutWidget)
        self.sbox_caja.setObjectName(u"sbox_caja")
        self.sbox_caja.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.sbox_caja)

        self.l_cambio = QLabel(self.formLayoutWidget)
        self.l_cambio.setObjectName(u"l_cambio")
        self.l_cambio.setFont(font1)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.l_cambio)

        self.dbox_cambio = QDoubleSpinBox(self.formLayoutWidget)
        self.dbox_cambio.setObjectName(u"dbox_cambio")
        self.dbox_cambio.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.dbox_cambio.setMaximum(500000.000000000000000)
        self.dbox_cambio.setSingleStep(20.000000000000000)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.dbox_cambio)


        self.retranslateUi(abrir_caja_dialog)
        self.buttonBox.accepted.connect(abrir_caja_dialog.accept)
        self.buttonBox.rejected.connect(abrir_caja_dialog.reject)

        QMetaObject.connectSlotsByName(abrir_caja_dialog)
    # setupUi

    def retranslateUi(self, abrir_caja_dialog):
        abrir_caja_dialog.setWindowTitle(QCoreApplication.translate("abrir_caja_dialog", u"Abrir caja", None))
        self.l_sucursal.setText(QCoreApplication.translate("abrir_caja_dialog", u"Sucursal", None))
        self.l_caja.setText(QCoreApplication.translate("abrir_caja_dialog", u"Caja", None))
        self.l_cambio.setText(QCoreApplication.translate("abrir_caja_dialog", u"Cambio", None))
    # retranslateUi

class ConfigDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_abrir_caja_dialog()
        self.ui.setupUi(self)