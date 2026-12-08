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
from pyqtgraph import PlotWidget

from untitled import Ui_MainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.UI = Ui_MainWindow()
        self.UI.setupUi(self)
        self.sin_plot_widget = pg.PlotWidget()
        self.UI.verticalLayout.addWidget(self.sin_plot_widget)
        self.amp_plot_widget = pg.PlotWidget()
        self.UI.verticalLayout.addWidget(self.amp_plot_widget)
        self.amp_plot_widget.hide()

        self.sin_plot_widget.setBackground(None)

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
        self.sin = np.sin

        self.dt = 1e-3
        self.time = np.arange(0, 1 + self.dt, self.dt)

    def create_plot_widget(self):
        self.sinplot_widget.plot(self.time, self.sin)

    def create_plot_callbacks(self):
        self.UI.horizontalSlider.valueChanged.connect(self.update_plot)
        

    def update_plot(self):
        self.freq = self.UI.horizontalSlider.value()
        self.plot_widget.setData(self.time, np.sin())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.setWindowIcon(QtGui.QIcon('./app.ico'))
    window.show()
    sys.exit(app.exec())


