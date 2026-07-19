from PyQt5 import QtWidgets
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt

class MplCanvas(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(MplCanvas, self).__init__(parent)
        # CREATE FIGURE AND SETTINGS
        self.figure = plt.figure()
        self.figure.patch.set_facecolor("None")
        self.canvas = FigureCanvas(self.figure)
        self.axes = self.figure.add_subplot(111)
        self.axes.patch.set_alpha(0.3)
        self.axes.spines['left'].set_color('black')
        self.axes.spines['bottom'].set_color('black')
        self.axes.tick_params(axis='x', colors='black')
        self.axes.tick_params(axis='y', colors='black')
        # Make the background of the canvas transparent
        self.canvas.setStyleSheet("background-color:transparent;")
        self.setLayout(QtWidgets.QVBoxLayout())
        self.layout().addWidget(self.canvas, 1)

    def getAxes(self):
        print("test axes.")
        return self.axes

    def plot(self, vect, color='blue', linewidth=1.5):
        self.axes.cla()
        self.axes.plot(vect, color=color, linewidth=linewidth)
        self.canvas.draw()
        plt.close('all')

    def plot2(self, t, vect, title, color='blue', linewidth=1.5):
        self.axes.cla()
        if len(t) == len(vect):
            self.axes.plot(t, vect, color=color, linewidth=linewidth)
            self.axes.set_title(title)
        else:
            print("Error: The dimensions of t and vect do not match")
        self.canvas.draw()
        plt.close('all')

    def plot_name(self, vect, title, color='blue', linewidth=1.5):
        self.axes.cla()
        self.axes.plot(vect, color=color, linewidth=linewidth)
        self.axes.set_title(title)
        self.canvas.draw()
        plt.close('all')

    def plot_name1(self, t, vect, title, color='blue', linewidth=1.5):
        self.axes.cla()
        if len(t) == len(vect):
            self.axes.plot(t, vect, color=color, linewidth=linewidth)
            self.axes.set_title(title)
        else:
            print("Error: The dimensions of t and vect do not match")
        self.canvas.draw()
        plt.close('all')




