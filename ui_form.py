# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_Main(object):
    def setupUi(self, Main):
        if not Main.objectName():
            Main.setObjectName(u"Main")
        Main.resize(800, 600)
        self.actionFormOperator = QAction(Main)
        self.actionFormOperator.setObjectName(u"actionFormOperator")
        self.actionFormHauling = QAction(Main)
        self.actionFormHauling.setObjectName(u"actionFormHauling")
        self.actionFormChecklistUnit = QAction(Main)
        self.actionFormChecklistUnit.setObjectName(u"actionFormChecklistUnit")
        self.actionFormTroubleUnit = QAction(Main)
        self.actionFormTroubleUnit.setObjectName(u"actionFormTroubleUnit")
        self.actionFormHauling_2 = QAction(Main)
        self.actionFormHauling_2.setObjectName(u"actionFormHauling_2")
        self.centralwidget = QWidget(Main)
        self.centralwidget.setObjectName(u"centralwidget")
        Main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 22))
        self.FormPertambangan = QMenu(self.menubar)
        self.FormPertambangan.setObjectName(u"FormPertambangan")
        Main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Main)
        self.statusbar.setObjectName(u"statusbar")
        Main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.FormPertambangan.menuAction())
        self.FormPertambangan.addAction(self.actionFormOperator)
        self.FormPertambangan.addAction(self.actionFormChecklistUnit)
        self.FormPertambangan.addAction(self.actionFormTroubleUnit)
        self.FormPertambangan.addAction(self.actionFormHauling_2)

        self.retranslateUi(Main)

        QMetaObject.connectSlotsByName(Main)
    # setupUi

    def retranslateUi(self, Main):
        Main.setWindowTitle(QCoreApplication.translate("Main", u"Main", None))
        self.actionFormOperator.setText(QCoreApplication.translate("Main", u"FormOperator", None))
        self.actionFormHauling.setText(QCoreApplication.translate("Main", u"FormHauking", None))
        self.actionFormChecklistUnit.setText(QCoreApplication.translate("Main", u"FormChecklistUnit", None))
        self.actionFormTroubleUnit.setText(QCoreApplication.translate("Main", u"FormTroubleUnit", None))
        self.actionFormHauling_2.setText(QCoreApplication.translate("Main", u"FormHauling", None))
        self.FormPertambangan.setTitle(QCoreApplication.translate("Main", u"Form Pertambangan", None))
    # retranslateUi

