import sys
from PySide6 import QtGui
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QMainWindow,
                               QApplication,
                               QPushButton,
                               QWidget,
                               QHBoxLayout,
                               QVBoxLayout,
                               QSplitter, QSlider)
import pyqtgraph as pg
import numpy as np


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.freq = None
        self.cos = None
        self.sin = None
        self.splitter = None
        self.plot_widget = None
        self.sin_slider = None
        self.cos_slider = None
        self.figure_layout = None
        self.figure_widget = None
        self.cos_btn = None
        self.sin_btn = None
        self.settings_layout = None
        self.settings_widget = None
        self.setWindowTitle("Harmonic Viewer")
        self.setupUi()

        self.dt = 1e-3
        self.time = np.arange(0, 1 + self.dt, self.dt)

    def setupUi(self):
        self.settings_widget = QWidget()
        self.settings_layout = QVBoxLayout(self.settings_widget)
        self.sin_btn = QPushButton("sin(t)")
        self.cos_btn = QPushButton("cos(t)")
        self.settings_layout.addWidget(self.sin_btn)
        self.settings_layout.addWidget(self.cos_btn)
        self.settings_layout.addStretch()

        self.figure_widget = QWidget()
        self.figure_layout = QVBoxLayout(self.figure_widget)


        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setBackground(None)
        self.figure_layout.addWidget(self.plot_widget)


        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        self.splitter.addWidget(self.settings_widget)
        self.splitter.addWidget(self.figure_widget)


        self.setCentralWidget(self.splitter)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.setWindowIcon(QtGui.QIcon('./app.ico'))
    window.show()
    sys.exit(app.exec())


