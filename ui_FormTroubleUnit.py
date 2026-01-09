# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FormTroubleUnit.ui'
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
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QTextEdit, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(548, 387)
        self.labelKeteranganUnit = QLabel(Form)
        self.labelKeteranganUnit.setObjectName(u"labelKeteranganUnit")
        self.labelKeteranganUnit.setGeometry(QRect(60, 70, 91, 16))
        self.labelOperator = QLabel(Form)
        self.labelOperator.setObjectName(u"labelOperator")
        self.labelOperator.setGeometry(QRect(60, 130, 61, 16))
        self.textEdit = QTextEdit(Form)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setGeometry(QRect(170, 60, 191, 41))
        self.cmbOperator = QComboBox(Form)
        self.cmbOperator.setObjectName(u"cmbOperator")
        self.cmbOperator.setGeometry(QRect(170, 130, 191, 22))
        self.btnTambah = QPushButton(Form)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(70, 180, 75, 24))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(190, 180, 75, 24))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(310, 180, 75, 24))
        self.tableView = QTableWidget(Form)
        self.tableView.setObjectName(u"tableView")
        self.tableView.setGeometry(QRect(70, 210, 391, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.labelKeteranganUnit.setText(QCoreApplication.translate("Form", u"Keterangan Unit", None))
        self.labelOperator.setText(QCoreApplication.translate("Form", u"Operator", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"Tambah", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
    # retranslateUi

