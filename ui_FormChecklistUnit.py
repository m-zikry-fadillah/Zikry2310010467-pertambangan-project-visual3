# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FormChecklistUnit.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(508, 406)
        self.labelListUnit = QLabel(Form)
        self.labelListUnit.setObjectName(u"labelListUnit")
        self.labelListUnit.setGeometry(QRect(40, 40, 49, 16))
        self.labelOperator = QLabel(Form)
        self.labelOperator.setObjectName(u"labelOperator")
        self.labelOperator.setGeometry(QRect(40, 100, 49, 16))
        self.txtListUnit = QLineEdit(Form)
        self.txtListUnit.setObjectName(u"txtListUnit")
        self.txtListUnit.setGeometry(QRect(130, 40, 211, 22))
        self.btnTambah = QPushButton(Form)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(60, 160, 75, 24))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(170, 160, 75, 24))
        self.cmbOperator = QComboBox(Form)
        self.cmbOperator.setObjectName(u"cmbOperator")
        self.cmbOperator.setGeometry(QRect(130, 100, 211, 22))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(280, 160, 75, 24))
        self.tblChecklistUnit = QTableWidget(Form)
        self.tblChecklistUnit.setObjectName(u"tblChecklistUnit")
        self.tblChecklistUnit.setGeometry(QRect(50, 190, 381, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.labelListUnit.setText(QCoreApplication.translate("Form", u"List Unit", None))
        self.labelOperator.setText(QCoreApplication.translate("Form", u"Operator", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"Tambah", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
    # retranslateUi

