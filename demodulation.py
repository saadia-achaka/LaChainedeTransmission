from PyQt5 import QtCore, QtGui, QtWidgets
from codage_en_ligne import Codage, Filtre_emi, Modulation
from graphdisplay import MplCanvas

class Ui_Form(QtCore.QObject):
     # Signal émis lors de la réception
    sorti_Lrecepteur = QtCore.pyqtSignal(list, int, list)
    def __init__(self, parent=None):
        super().__init__(parent)
    entrez_Mn_canal = []
    Ts = 0
    mode = str
    #Méthode pour définir les données d'entrée du canal
    def setEntrez_MNCanal(self, entrez_Mn_canal, Ts, mode, entrez_Mn_Filtre):
        self.mode = mode
        self.Ts = Ts
        self.entrez_Mn_canal = entrez_Mn_canal
        self.entrez_Mn_Filtre = entrez_Mn_Filtre
        self.emit_recpteur()

    def getEntrez_MNCanal(self):
        return self.entrez_Mn_canal

    def getEntrez_MNfiltre(self):
        return self.entrez_Mn_Filtre

    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(800, 600)
        Form.setMinimumSize(QtCore.QSize(800, 600))
        Form.setMaximumSize(QtCore.QSize(800, 600))

        self.frame = QtWidgets.QFrame(Form)
        self.frame.setGeometry(QtCore.QRect(0, 0, 800, 600))
        self.frame.setMinimumSize(QtCore.QSize(800, 600))
        self.frame.setMaximumSize(QtCore.QSize(800, 600))
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.frame.setStyleSheet("background-color: #E0F7FA;")

        self.verticalLayout = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout.setObjectName("verticalLayout")

        self.frame_2 = QtWidgets.QFrame(self.frame)
        self.frame_2.setMaximumSize(QtCore.QSize(16777215, 70))
        self.frame_2.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_2.setObjectName("frame_2")
        self.gridLayout_2 = QtWidgets.QGridLayout(self.frame_2)
        self.gridLayout_2.setObjectName("gridLayout_2")

        spacerItem = QtWidgets.QSpacerItem(161, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_2.addItem(spacerItem, 0, 0, 1, 1)

        self.label = QtWidgets.QLabel(self.frame_2)
        font = QtGui.QFont()
        font.setPointSize(20)
        self.label.setFont(font)
        self.label.setStyleSheet("color: black;")
        self.label.setObjectName("label")
        self.gridLayout_2.addWidget(self.label, 0, 1, 1, 1)

        spacerItem1 = QtWidgets.QSpacerItem(161, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_2.addItem(spacerItem1, 0, 2, 1, 1)
        self.verticalLayout.addWidget(self.frame_2)

        self.frame_4 = QtWidgets.QFrame(self.frame)
        self.frame_4.setMinimumSize(QtCore.QSize(0, 212))
        self.frame_4.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_4.setObjectName("frame_4")

        self.horizontalLayout = QtWidgets.QHBoxLayout(self.frame_4)
        self.horizontalLayout.setObjectName("horizontalLayout")

        spacerItemLeft = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItemLeft)

        self.widget_demodulation = MplCanvas(self.frame_4)
        self.widget_demodulation.setMinimumSize(QtCore.QSize(360, 210))
        self.widget_demodulation.setObjectName("widget_demodulation")
        self.horizontalLayout.addWidget(self.widget_demodulation)

        spacerItemRight = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItemRight)

        self.verticalLayout.addWidget(self.frame_4)

        self.frame_8 = QtWidgets.QFrame(self.frame)
        self.frame_8.setMaximumSize(QtCore.QSize(16777215, 40))
        self.frame_8.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_8.setObjectName("frame_8")
        self.gridLayout = QtWidgets.QGridLayout(self.frame_8)
        self.gridLayout.setObjectName("gridLayout")

        spacerItem2 = QtWidgets.QSpacerItem(350, 17, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout.addItem(spacerItem2, 0, 0, 1, 1)
        # Connexion du clic sur le bouton pour fermer la fenêtre
        self.pushButton_exit = QtWidgets.QPushButton(self.frame_8)
        self.pushButton_exit.setStyleSheet("background-color: #00796B; color: black;")
        self.pushButton_exit.setObjectName("pushButton_exit")
        self.gridLayout.addWidget(self.pushButton_exit, 0, 1, 1, 1)
        self.verticalLayout.addWidget(self.frame_8)

        Form.setWindowTitle("Démodulation")
        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Démodulation"))
        self.label.setText(_translate("Form", "Démodulation"))
        self.pushButton_exit.setText(_translate("Form", "éxit"))
        self.pushButton_exit.clicked.connect(Form.close)

    def emit_recpteur(self):
        entre_code = self.getEntrez_MNCanal()
        # Démodulation des données avec le filtre approprié
        entre_code_demodu = list(Modulation().demodulation(self.getEntrez_MNfiltre()))
        # Affichage des données démodulées sur le widget
        self.widget_demodulation.plot_name(entre_code_demodu, "démodulation")
        # Émission du signal de sortie avec les données démodulées
        self.sorti_Lrecepteur.emit(entre_code_demodu, self.Ts, self.getEntrez_MNfiltre())
