# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FormHauling.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateTimeEdit, QFormLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTableView, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(599, 427)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(110, 40, 381, 171))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.labelLoading = QLabel(self.formLayoutWidget)
        self.labelLoading.setObjectName(u"labelLoading")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelLoading)

        self.loadingLineEdit = QLineEdit(self.formLayoutWidget)
        self.loadingLineEdit.setObjectName(u"loadingLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.loadingLineEdit)

        self.labelDumping = QLabel(self.formLayoutWidget)
        self.labelDumping.setObjectName(u"labelDumping")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelDumping)

        self.dumpingLineEdit = QLineEdit(self.formLayoutWidget)
        self.dumpingLineEdit.setObjectName(u"dumpingLineEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.dumpingLineEdit)

        self.labelLokasiLoading = QLabel(self.formLayoutWidget)
        self.labelLokasiLoading.setObjectName(u"labelLokasiLoading")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelLokasiLoading)

        self.lokasiLoadingLineEdit = QLineEdit(self.formLayoutWidget)
        self.lokasiLoadingLineEdit.setObjectName(u"lokasiLoadingLineEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lokasiLoadingLineEdit)

        self.labelLokasiHauling = QLabel(self.formLayoutWidget)
        self.labelLokasiHauling.setObjectName(u"labelLokasiHauling")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelLokasiHauling)

        self.lokasiHaulingLineEdit = QLineEdit(self.formLayoutWidget)
        self.lokasiHaulingLineEdit.setObjectName(u"lokasiHaulingLineEdit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lokasiHaulingLineEdit)

        self.labelWaktu = QLabel(self.formLayoutWidget)
        self.labelWaktu.setObjectName(u"labelWaktu")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.labelWaktu)

        self.waktuDateTimeEdit = QDateTimeEdit(self.formLayoutWidget)
        self.waktuDateTimeEdit.setObjectName(u"waktuDateTimeEdit")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.waktuDateTimeEdit)

        self.labelOperator = QLabel(self.formLayoutWidget)
        self.labelOperator.setObjectName(u"labelOperator")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.labelOperator)

        self.operatorComboBox = QComboBox(self.formLayoutWidget)
        self.operatorComboBox.setObjectName(u"operatorComboBox")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.operatorComboBox)

        self.btnTambah = QPushButton(Form)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(120, 240, 75, 24))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(230, 240, 75, 24))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(340, 240, 75, 24))
        self.tblDataHauling = QTableView(Form)
        self.tblDataHauling.setObjectName(u"tblDataHauling")
        self.tblDataHauling.setGeometry(QRect(100, 280, 401, 131))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.labelLoading.setText(QCoreApplication.translate("Form", u"Loading", None))
        self.labelDumping.setText(QCoreApplication.translate("Form", u"Dumping", None))
        self.labelLokasiLoading.setText(QCoreApplication.translate("Form", u"Lokasi Loading", None))
        self.labelLokasiHauling.setText(QCoreApplication.translate("Form", u"Lokasi Hauling", None))
        self.labelWaktu.setText(QCoreApplication.translate("Form", u"Waktu", None))
        self.labelOperator.setText(QCoreApplication.translate("Form", u"Operator", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"Tambah", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
    # retranslateUi

