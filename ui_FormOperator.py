# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FormOperator.ui'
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
from PySide6.QtWidgets import (QApplication, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableView, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(522, 400)
        self.labelNama = QLabel(Form)
        self.labelNama.setObjectName(u"labelNama")
        self.labelNama.setGeometry(QRect(50, 40, 91, 16))
        self.txtNama = QLineEdit(Form)
        self.txtNama.setObjectName(u"txtNama")
        self.txtNama.setGeometry(QRect(180, 40, 113, 22))
        self.btnTambah = QPushButton(Form)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(50, 90, 71, 24))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(160, 90, 75, 24))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(270, 90, 75, 24))
        self.tblOperator = QTableView(Form)
        self.tblOperator.setObjectName(u"tblOperator")
        self.tblOperator.setGeometry(QRect(30, 140, 381, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.labelNama.setText(QCoreApplication.translate("Form", u"Nama Operator :", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"Tambah", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
    # retranslateUi

