# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (
    QCoreApplication, QMetaObject, QRect, Qt
)
from PySide6.QtWidgets import (
    QApplication, QLabel, QMainWindow, QPlainTextEdit,
    QPushButton, QStatusBar, QWidget, QComboBox, QSlider
)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName("MainWindow")
        MainWindow.resize(640, 500)

        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # ======================
        # App Title
        # ======================
        self.appTitle = QLabel(self.centralwidget)
        self.appTitle.setGeometry(QRect(260, 25, 200, 45))
        self.appTitle.setStyleSheet(
            "font-size: 28px; font-weight: bold; color: white;"
        )

        # ======================
        # Theme Buttons
        # ======================
        self.darkModeBtn = QPushButton(self.centralwidget)
        self.darkModeBtn.setGeometry(QRect(520, 20, 50, 26))
        self.darkModeBtn.setText("Dark")
        self.darkModeBtn.setToolTip("Switch to Dark Mode")

        self.lightModeBtn = QPushButton(self.centralwidget)
        self.lightModeBtn.setGeometry(QRect(575, 20, 50, 26))
        self.lightModeBtn.setText("Light")
        self.lightModeBtn.setToolTip("Switch to Light Mode")

        # ======================
        # Text label
        # ======================
        self.textTitle = QLabel(self.centralwidget)
        self.textTitle.setGeometry(QRect(40, 70, 250, 30))
        self.textTitle.setStyleSheet(
            "font-size: 16px; color: white;"
        )

        # ======================
        # Text input
        # ======================
        self.textArea = QPlainTextEdit(self.centralwidget)
        self.textArea.setGeometry(QRect(40, 110, 551, 260))
        self.textArea.setStyleSheet(
            "font-size: 18px; color: white; padding: 8px;"
        )

        # ======================
        # Buttons
        # ======================
        self.convertbtn = QPushButton(self.centralwidget)
        self.convertbtn.setGeometry(QRect(40, 380, 391, 41))

        self.playbtn_2 = QPushButton(self.centralwidget)
        self.playbtn_2.setGeometry(QRect(440, 380, 70, 41))

        self.stopbtn = QPushButton(self.centralwidget)
        self.stopbtn.setGeometry(QRect(520, 380, 70, 41))

        # ======================
        # Voice selector
        # ======================
        self.voiceComboBox = QComboBox(self.centralwidget)
        self.voiceComboBox.setGeometry(QRect(40, 440, 150, 30))
        self.voiceComboBox.setToolTip("Select voice")

        # ======================
        # Speech Speed
        # ======================
        self.rateLabel = QLabel(self.centralwidget)
        self.rateLabel.setGeometry(QRect(200, 410, 120, 20))
        self.rateLabel.setStyleSheet("color: white; font-size: 12px;")
        self.rateLabel.setText("Speech Speed")

        self.rateValueLabel = QLabel(self.centralwidget)
        self.rateValueLabel.setGeometry(QRect(320, 415, 60, 20))  # moved down 5px
        self.rateValueLabel.setStyleSheet(
            "color: #00ffcc; font-size: 12px;"
        )
        self.rateValueLabel.setText("160")

        self.rateSlider = QSlider(self.centralwidget)
        self.rateSlider.setGeometry(QRect(200, 440, 150, 30))
        self.rateSlider.setOrientation(Qt.Horizontal)
        self.rateSlider.setMinimum(100)
        self.rateSlider.setMaximum(300)
        self.rateSlider.setValue(160)
        self.rateSlider.setToolTip(
            "Controls how fast the voice speaks\nLower = slower, Higher = faster"
        )

        # ======================
        # Volume
        # ======================
        self.volumeLabel = QLabel(self.centralwidget)
        self.volumeLabel.setGeometry(QRect(360, 410, 120, 20))
        self.volumeLabel.setStyleSheet("color: white; font-size: 12px;")
        self.volumeLabel.setText("Volume")

        self.volumeValueLabel = QLabel(self.centralwidget)
        self.volumeValueLabel.setGeometry(QRect(480, 415, 60, 20))  # moved down 5px
        self.volumeValueLabel.setStyleSheet(
            "color: #00ffcc; font-size: 12px;"
        )
        self.volumeValueLabel.setText("100%")

        self.volumeSlider = QSlider(self.centralwidget)
        self.volumeSlider.setGeometry(QRect(360, 440, 150, 30))
        self.volumeSlider.setOrientation(Qt.Horizontal)
        self.volumeSlider.setMinimum(0)
        self.volumeSlider.setMaximum(100)
        self.volumeSlider.setValue(100)
        self.volumeSlider.setToolTip(
            "Controls how loud the voice is\n0% = mute, 100% = full volume"
        )

        # ======================
        # Live value updates
        # ======================
        self.rateSlider.valueChanged.connect(
            lambda v: self.rateValueLabel.setText(str(v))
        )
        self.volumeSlider.valueChanged.connect(
            lambda v: self.volumeValueLabel.setText(f"{v}%")
        )

        MainWindow.setCentralWidget(self.centralwidget)

        self.statusbar = QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(
            QCoreApplication.translate("MainWindow", "Talkify", None)
        )
        self.appTitle.setText(
            QCoreApplication.translate("MainWindow", "Talkify", None)
        )
        self.textTitle.setText(
            QCoreApplication.translate("MainWindow", "Write or paste your text:", None)
        )
        self.convertbtn.setText(
            QCoreApplication.translate("MainWindow", "Convert to audio", None)
        )
        self.playbtn_2.setText(
            QCoreApplication.translate("MainWindow", "Play", None)
        )
        self.stopbtn.setText(
            QCoreApplication.translate("MainWindow", "Stop", None)
        )
