#Importations de Modules
from PyQt5 import QtCore, QtGui, QtWidgets
from graphdisplay import MplCanvas
from gestion_data import Gestion_data
from codage_en_ligne import Codage

#Définition de la Classe Ui_Form
class Ui_Form(QtCore.QObject):
    sorti_Lcode = QtCore.pyqtSignal(list, int)
    def __init__(self, parent=None):
        super().__init__(parent)
     
     #Configuration de l'Interface Utilisateur
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(600, 800)
        Form.setMinimumSize(QtCore.QSize(585, 610))
        Form.setMaximumSize(QtCore.QSize(585, 610))
        Form.setStyleSheet("background-color: #E0F7FA;")
        #Disposition Verticale
        self.verticalLayout = QtWidgets.QVBoxLayout(Form)
        self.verticalLayout.setObjectName("verticalLayout")
         #Ajout de Widgets et Cadres
        self.frame_3 = QtWidgets.QFrame(Form)
        self.frame_3.setMaximumSize(QtCore.QSize(16777215, 60))
        self.frame_3.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_3.setObjectName("frame_3")
        self.gridLayout_6 = QtWidgets.QGridLayout(self.frame_3)
        self.gridLayout_6.setObjectName("gridLayout_6")

        self.label_sbe_titre_2 = QtWidgets.QLabel(self.frame_3)
        self.label_sbe_titre_2.setMinimumSize(QtCore.QSize(0, 60))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.label_sbe_titre_2.setFont(font)
        self.label_sbe_titre_2.setAlignment(QtCore.Qt.AlignCenter)
        self.label_sbe_titre_2.setObjectName("label_sbe_titre_2")
        self.gridLayout_6.addWidget(self.label_sbe_titre_2, 0, 1, 1, 1)

        self.verticalLayout.addWidget(self.frame_3)
        #Configuration du Cadre pour l'Entrée de Ts
        self.frame_13 = QtWidgets.QFrame(Form)
        self.frame_13.setMaximumSize(QtCore.QSize(16777215, 50))
        self.frame_13.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_13.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_13.setObjectName("frame_13")
        self.horizontalLayout_Ts = QtWidgets.QHBoxLayout(self.frame_13)
        self.horizontalLayout_Ts.setObjectName("horizontalLayout_Ts")

        self.label = QtWidgets.QLabel(self.frame_13)
        self.label.setMinimumSize(QtCore.QSize(75, 0))
        font.setPointSize(12)
        self.label.setFont(font)
        self.label.setText("Entrer Ts:")
        self.horizontalLayout_Ts.addWidget(self.label)

        self.spinBox_Ts = QtWidgets.QSpinBox(self.frame_13)
        self.spinBox_Ts.setMinimum(1)
        self.spinBox_Ts.setMaximum(10000)
        self.spinBox_Ts.setValue(100)
        self.spinBox_Ts.setMinimumSize(QtCore.QSize(131, 22))
        self.horizontalLayout_Ts.addWidget(self.spinBox_Ts)
        self.verticalLayout.addWidget(self.frame_13)
        #Configuration du Cadre pour Entrer des Données
        self.frame_data = QtWidgets.QFrame(Form)
        self.frame_data.setMaximumSize(QtCore.QSize(16777215, 50))
        self.frame_data.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_data.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_data.setObjectName("frame_data")
        self.horizontalLayout_data = QtWidgets.QHBoxLayout(self.frame_data)

        self.pushButton_sbe_data = QtWidgets.QPushButton(self.frame_data)
        self.pushButton_sbe_data.setText("Entrer data")
        self.pushButton_sbe_data.setStyleSheet("background-color: #00796B; color: white;")
        self.horizontalLayout_data.addWidget(self.pushButton_sbe_data)

        self.lineEdit_sbe_datatest_2 = QtWidgets.QLineEdit(self.frame_data)
        self.lineEdit_sbe_datatest_2.setText("1")
        self.lineEdit_sbe_datatest_2.setStyleSheet("background-color: #B2DFDB; color: black;")
        self.horizontalLayout_data.addWidget(self.lineEdit_sbe_datatest_2)
        self.verticalLayout.addWidget(self.frame_data)
        #Bouton pour Générer des Données Aléatoires
        self.pushButton_sbe_generez_2 = QtWidgets.QPushButton(Form)
        self.pushButton_sbe_generez_2.setText("Aléatoire data")
        self.pushButton_sbe_generez_2.setStyleSheet("background-color: #00796B; color: white;")
        self.verticalLayout.addWidget(self.pushButton_sbe_generez_2)
        #Configuration des Graphiques
        self.graphsLayout = QtWidgets.QHBoxLayout()
        self.widget_sbe_2 = MplCanvas(Form)
        self.widget_sbe_2.setMinimumSize(QtCore.QSize(0, 300))
        self.graphsLayout.addWidget(self.widget_sbe_2)

        self.widget_sbe_3 = MplCanvas(Form)
        self.widget_sbe_3.setMinimumSize(QtCore.QSize(0, 300))
        self.graphsLayout.addWidget(self.widget_sbe_3)
        self.verticalLayout.addLayout(self.graphsLayout)
        #Espacement et Bouton de Sortie
        spacerItem = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout.addItem(spacerItem)

        self.horizontalLayout_exit = QtWidgets.QHBoxLayout()
        spacerItem2 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_exit.addItem(spacerItem2)

        self.pushButton_sbe_exit_2 = QtWidgets.QPushButton(Form)
        self.pushButton_sbe_exit_2.setText("Exit")
        self.pushButton_sbe_exit_2.setMinimumSize(QtCore.QSize(100, 40))
        self.pushButton_sbe_exit_2.setStyleSheet("background-color: #00796B; color: white;")
        self.horizontalLayout_exit.addWidget(self.pushButton_sbe_exit_2)
        self.verticalLayout.addLayout(self.horizontalLayout_exit)
        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

        # connect this button to function get text
        self.pushButton_sbe_generez_2.clicked.connect(self.getAleatoire)
        self.pushButton_sbe_data.clicked.connect(self.gettext)
        self.pushButton_sbe_exit_2.clicked.connect(Form.close)
    #Retranslation de l'Interface Utilisateur
    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Sequence binaire emise"))
        self.label_sbe_titre_2.setText(_translate("Form", "Sequence binaire emise"))
        self.label.setText(_translate("Form", "Entrer Ts:"))
        self.pushButton_sbe_data.setText(_translate("Form", "Entrer data"))
        self.lineEdit_sbe_datatest_2.setPlaceholderText(_translate("Form", "Entrez un signal (max 10)"))
        self.pushButton_sbe_generez_2.setText(_translate("Form", "Aléatoire data"))
        self.pushButton_sbe_exit_2.setText(_translate("Form", "Exit"))
    #Méthode pour Obtenir le Texte Entré
    def gettext(self):
        self.Ts = self.spinBox_Ts.value()
        if self.lineEdit_sbe_datatest_2.text():
            lineEdit_sbe_datatest = [int(input) for input in self.lineEdit_sbe_datatest_2.text()]
        else:
            lineEdit_sbe_datatest = [1]
        codage = Codage(self.Ts, lineEdit_sbe_datatest, 1)
        codeur_normal = codage.normal_coder()
        codeur_clk = codage.CLK()
        self.widget_sbe_3.plot_name(codeur_normal, "Signal")
        self.widget_sbe_2.plot_name(codeur_clk, "Horloge")
        self.sorti_Lcode.emit(lineEdit_sbe_datatest, self.Ts)
    #Méthode pour Générer des Données Aléatoires
    def getAleatoire(self):
        self.Ts = self.spinBox_Ts.value()
        lineEdit_sbe_datatest = Gestion_data.rand_data(10)
        data = [str(i) for i in lineEdit_sbe_datatest]
        res = str("".join(data))
        self.lineEdit_sbe_datatest_2.setText(res)
        codage = Codage(self.Ts, lineEdit_sbe_datatest, 1)
        codeur_normal = codage.normal_coder()
        codeur_clk = codage.CLK()
        self.widget_sbe_3.plot_name(codeur_normal, "Signal")
        self.widget_sbe_2.plot_name(codeur_clk, "Horloge")
        self.sorti_Lcode.emit(lineEdit_sbe_datatest, self.Ts)




 

