from PyQt5 import QtCore, QtGui, QtWidgets
import type_codage
import Sequence_emit
import modulation
import Filtre_emession
import canal_bruit
import demodulation
import recepteur
import horloge
import decision
import Sequence_recus



class Ui_Form(object):

    def __init__(self):
        self.initComponents()

    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(1000, 600)
        Form.setMinimumSize(QtCore.QSize(1000, 600))
        Form.setMaximumSize(QtCore.QSize(1000, 600))
      
        self.frame = QtWidgets.QFrame(Form)
        self.frame.setGeometry(QtCore.QRect(0, 10, 998, 581))
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.frame.setStyleSheet("background-color: #E0F7FA;")
        self.verticalLayoutMain = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayoutMain.setObjectName("verticalLayoutMain")
        
        # Logo Layout
        self.logoLayout = QtWidgets.QHBoxLayout()
        self.logoLayout.setObjectName("logoLayout")

        self.logoLeft = QtWidgets.QLabel(self.frame)
        self.logoLeft.setPixmap(QtGui.QPixmap("logo-UNIV.PNG"))  # Adjust the path as needed
        self.logoLeft.setAlignment(QtCore.Qt.AlignLeft)
        self.logoLayout.addWidget(self.logoLeft)

        self.logoRight = QtWidgets.QLabel(self.frame)
        self.logoRight.setPixmap(QtGui.QPixmap("Logo-MIT.PNG"))  # Adjust the path as needed
        self.logoRight.setAlignment(QtCore.Qt.AlignRight)
        self.logoLayout.addWidget(self.logoRight)

        self.verticalLayoutMain.addLayout(self.logoLayout)

        # Title Layout
        self.titleLayout = QtWidgets.QHBoxLayout()
        self.titleLayout.setObjectName("titleLayout")
        
        self.label = QtWidgets.QLabel(self.frame)
        font = QtGui.QFont()
        font.setPointSize(20)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        
        self.titleLayout.addWidget(self.label)
        self.verticalLayoutMain.addLayout(self.titleLayout)
        
        # Horizontal Layout for Buttons
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")

        # Left Vertical Layout
        self.leftLayout = QtWidgets.QVBoxLayout()
        self.leftLayout.setObjectName("leftLayout")
        
        self.pushButton_sbe = QtWidgets.QPushButton(self.frame)
        self.pushButton_sbe.setObjectName("pushButton_sbe")
        self.pushButton_sbe.setStyleSheet("background-color: #00796B; color: white;")
        self.leftLayout.addWidget(self.pushButton_sbe)
        
        self.pushButton_code = QtWidgets.QPushButton(self.frame)
        self.pushButton_code.setObjectName("pushButton_code")
        self.pushButton_code.setStyleSheet("background-color: #00796B; color: white;")
        self.leftLayout.addWidget(self.pushButton_code)
        
        self.pushButton_fd = QtWidgets.QPushButton(self.frame)
        self.pushButton_fd.setObjectName("pushButton_fd")
        self.pushButton_fd.setStyleSheet("background-color: #00796B; color: white;")
        self.leftLayout.addWidget(self.pushButton_fd)
        
        self.pushButton_modulation = QtWidgets.QPushButton(self.frame)
        self.pushButton_modulation.setObjectName("pushButton_modulation")
        self.pushButton_modulation.setStyleSheet("background-color: #00796B; color: white;")
        self.leftLayout.addWidget(self.pushButton_modulation)
        
        self.horizontalLayout.addLayout(self.leftLayout)

        # Center Layout
        self.centerLayout = QtWidgets.QVBoxLayout()
        self.centerLayout.setObjectName("centerLayout")
        
        spacerItem = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.centerLayout.addItem(spacerItem)
        
        self.pushButton_canal = QtWidgets.QPushButton(self.frame)
        self.pushButton_canal.setObjectName("pushButton_canal")
        self.pushButton_canal.setStyleSheet("background-color: #00796B; color: white;")
        self.centerLayout.addWidget(self.pushButton_canal)
        
        spacerItem1 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.centerLayout.addItem(spacerItem1)
        
        self.horizontalLayout.addLayout(self.centerLayout)

        # Right Vertical Layout
        self.rightLayout = QtWidgets.QVBoxLayout()
        self.rightLayout.setObjectName("rightLayout")
        
        self.pushButton_10 = QtWidgets.QPushButton(self.frame)
        self.pushButton_10.setObjectName("pushButton_10")
        self.pushButton_10.setStyleSheet("background-color: #00796B; color: white;")
        self.rightLayout.addWidget(self.pushButton_10)
        
        self.pushButton_decision = QtWidgets.QPushButton(self.frame)
        self.pushButton_decision.setObjectName("pushButton_decision")
        self.pushButton_decision.setStyleSheet("background-color: #00796B; color: white;")
        self.rightLayout.addWidget(self.pushButton_decision)
        
        self.pushButton_horloge = QtWidgets.QPushButton(self.frame)
        self.pushButton_horloge.setObjectName("pushButton_horloge")
        self.pushButton_horloge.setStyleSheet("background-color: #00796B; color: white;")
        self.rightLayout.addWidget(self.pushButton_horloge)
        
        self.pushButton_fr = QtWidgets.QPushButton(self.frame)
        self.pushButton_fr.setObjectName("pushButton_fr")
        self.pushButton_fr.setStyleSheet("background-color: #00796B; color: white;")
        self.rightLayout.addWidget(self.pushButton_fr)
        
        self.pushButton_demodulation = QtWidgets.QPushButton(self.frame)
        self.pushButton_demodulation.setObjectName("pushButton_demodulation")
        self.pushButton_demodulation.setStyleSheet("background-color: #00796B; color: white;")
        self.rightLayout.addWidget(self.pushButton_demodulation)
        
        self.horizontalLayout.addLayout(self.rightLayout)

        self.verticalLayoutMain.addLayout(self.horizontalLayout)

        Form.setWindowTitle("CTN")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Simulation d'un chaine de transmission "))
        self.label.setText(_translate("Form", "Chaine de Transmission Numerique"))
        self.pushButton_sbe.setText(_translate("Form", "Sequence binaire emis"))
        self.pushButton_code.setText(_translate("Form", " Code en ligne "))
        self.pushButton_fd.setText(_translate("Form", "Filtre d'émission"))
        self.pushButton_modulation.setText(_translate("Form", "Modulation "))
        self.pushButton_canal.setText(_translate("Form", "Canal de Propagation(avec Bruit)"))
        self.pushButton_10.setText(_translate("Form", "Séquence binaire recus"))
        self.pushButton_decision.setText(_translate("Form", "Décecision"))
        self.pushButton_horloge.setText(_translate("Form", "Horloge"))
        self.pushButton_fr.setText(_translate("Form", "Filtre de Réception"))
        self.pushButton_demodulation.setText(_translate("Form", "Démodulation"))

        

#Ajout des boutons et connexions:connectent chaque bouton à la méthode show de la fenêtre correspondante. Quand un bouton est cliqué, la fenêtre associée est affichée.

        self.pushButton_sbe.clicked.connect(self.data.show)     
        self.pushButton_code.clicked.connect(self.code.show)     
        self.pushButton_fd.clicked.connect(self.filtre.show)     
        self.pushButton_modulation.clicked.connect(self.modu.show)    
        self.pushButton_canal.clicked.connect(self.bruit.show)     
        self.pushButton_demodulation.clicked.connect(self.demodu.show) 
        self.pushButton_fr.clicked.connect(self.recept.show) 
        self.pushButton_horloge.clicked.connect(self.horloge.show) 
        self.pushButton_decision.clicked.connect(self.decis.show) 
        self.pushButton_10.clicked.connect(self.recu.show) 



#connectent les signaux de sortie de chaque étape aux entrées de la prochaine étape, simulant ainsi le flux de données à travers la chaîne de transmission
    def initComponents(self):
        self.data  = QtWidgets.QWidget()
        self.datanew = Sequence_emit.Ui_Form( )
        self.datanew.setupUi(self.data)


        self.code  = QtWidgets.QWidget()
        self.codeLine = type_codage.Ui_Form( )
        self.codeLine.setupUi(self.code)
        self.datanew.sorti_Lcode.connect(self.codeLine.setEntrez_MnSource)  


        self.filtre  = QtWidgets.QWidget()
        self.filtre_emit = Filtre_emession.Ui_Form()
        self.filtre_emit.setupUi(self.filtre)
        self.codeLine.sorti_Lfiltre.connect(self.filtre_emit.setEntrez_MNCode)  


        self.modu  = QtWidgets.QWidget()
        self.modu_new = modulation.Ui_Form()
        self.modu_new.setupUi(self.modu)
        self.filtre_emit.sorti_Lmodulation.connect(self.modu_new.setEntrez_MNFiltre)  


        self.bruit  = QtWidgets.QWidget()
        self.bruit_add = canal_bruit.Ui_Form()
        self.bruit_add.setupUi(self.bruit)
        self.modu_new.sorti_Lcanal.connect(self.bruit_add.setEntrez_MNModulation)  


        self.demodu  = QtWidgets.QWidget()
        self.demodu_new = demodulation.Ui_Form()
        self.demodu_new.setupUi(self.demodu)
        self.bruit_add.sorti_Ldemodulation.connect(self.demodu_new.setEntrez_MNCanal)  


        self.recept  = QtWidgets.QWidget()
        self.recepteur_new = recepteur.Ui_Form()
        self.recepteur_new.setupUi(self.recept)
        self.demodu_new.sorti_Lrecepteur.connect(self.recepteur_new.setEntrez_MNDemodulation)  

        self.horloge  = QtWidgets.QWidget()
        self.horloge_new = horloge.Ui_Form()
        self.horloge_new.setupUi(self.horloge)
        self.recepteur_new.sorti_Lhorloge.connect(self.horloge_new.setEntrez_MNReception)  

        self.decis  = QtWidgets.QWidget()
        self.decis_new = decision.Ui_Form()
        self.decis_new.setupUi(self.decis)
        self.recepteur_new.sorti_Ldecision.connect(self.decis_new.setEntrez_MNRecep_desc)    
        self.recu  = QtWidgets.QWidget()
        self.recu_new = Sequence_recus.Ui_Form()
        self.recu_new.setupUi(self.recu)
        self.decis_new.sorti_LseqRecus.connect(self.recu_new.setEntrez_MN_desc)  

#Exécution de l'application
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec_())




