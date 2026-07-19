
#Importsdes bibliotiques:
from PyQt5 import QtCore, QtGui, QtWidgets
import application

#Déclaration de la classe
class Ui_TelecomSum(object):
    #Constructeur et initialisation:
    def __init__(self):
        self.initComponents()     
#Configuration de l'interface utilisateur:
    def setupUi(self, TelecomSum):
        TelecomSum.setObjectName("CTN")
        TelecomSum.resize(800, 600)
        TelecomSum.setMinimumSize(QtCore.QSize(800, 600))
        TelecomSum.setMaximumSize(QtCore.QSize(800, 600))
        TelecomSum.setStyleSheet("QDialog { background: #f0f0f0; }")
        
        self.widget = QtWidgets.QWidget(TelecomSum)
        self.widget.setGeometry(QtCore.QRect(0, 0, 800, 600))
        self.widget.setObjectName("widget")
        
        self.verticalLayout = QtWidgets.QVBoxLayout(self.widget)
        self.verticalLayout.setContentsMargins(20, 20, 20, 20)
        self.verticalLayout.setSpacing(20)
        self.verticalLayout.setObjectName("verticalLayout")

        # Ajout des logos
        self.logoLayout = QtWidgets.QHBoxLayout()
        self.logoLayout.setObjectName("logoLayout")

        self.universityLogo = QtWidgets.QLabel(self.widget)
        self.universityLogo.setPixmap(QtGui.QPixmap("logo-UNIV.PNG"))
        self.universityLogo.setAlignment(QtCore.Qt.AlignLeft)
        self.logoLayout.addWidget(self.universityLogo)

        self.logoLayout.addStretch()

        self.departmentLogo = QtWidgets.QLabel(self.widget)
        self.departmentLogo.setPixmap(QtGui.QPixmap("Logo-MIT.PNG"))
        self.departmentLogo.setAlignment(QtCore.Qt.AlignRight)
        self.logoLayout.addWidget(self.departmentLogo)

        self.verticalLayout.addLayout(self.logoLayout)
       #Ajout d'un titre centré:
        self.title = QtWidgets.QLabel(self.widget)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        font = QtGui.QFont()
        font.setPointSize(30)
        font.setBold(True)
        self.title.setFont(font)
        self.title.setStyleSheet("color: #3b5998;")
        self.title.setText("La chaine de transmission numérique")
        self.verticalLayout.addWidget(self.title)

        # Ajout de l'image au centre
        self.imageLabel = QtWidgets.QLabel(self.widget)
        self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)
        pixmap = QtGui.QPixmap("Chaine-de-transmission-numerique.png")  
        pixmap = pixmap.scaledToWidth(400)  
        self.imageLabel.setPixmap(pixmap)
        self.verticalLayout.addWidget(self.imageLabel)

        # Ajout d'un bouton "Start":
        self.buttonWidget = QtWidgets.QWidget(self.widget)
        self.buttonLayout = QtWidgets.QHBoxLayout(self.buttonWidget)
        self.verticalLayout.addWidget(self.buttonWidget)

        self.verticalLayout.addStretch()

        self.startButton = QtWidgets.QPushButton(self.buttonWidget)
        font.setPointSize(18)
        self.startButton.setFont(font)
        self.startButton.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.startButton.setStyleSheet("""
            QPushButton {
                background-color: #3b5998;
                color: white;
                border-radius: 25px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #5b7bc0;
            }
        """)
        self.startButton.setText("Start")
        self.buttonLayout.addWidget(self.startButton)
        #Ajout d'un pied de page:
        self.footer = QtWidgets.QFrame(self.widget)
        self.footer.setMaximumSize(QtCore.QSize(16777215, 40))
        self.footer.setStyleSheet("QFrame { background: #ffffff; }")
        self.footer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.footer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.footer.setObjectName("footer")
        
        self.footerLayout = QtWidgets.QHBoxLayout(self.footer)
        self.footerLayout.setObjectName("footerLayout")
        
        self.labelCreatedBy = QtWidgets.QLabel(self.footer)
        font.setBold(True)
        font.setItalic(True)
        self.labelCreatedBy.setFont(font)
        self.labelCreatedBy.setStyleSheet("color: #00796B;")
        self.labelCreatedBy.setText("Crée par : Saadia ACHAKA")
        self.footerLayout.addWidget(self.labelCreatedBy)
        
        self.footerLayout.addStretch()
        
        self.labelSupervisedBy = QtWidgets.QLabel(self.footer)
        font.setBold(True)
        font.setItalic(True)
        self.labelSupervisedBy.setFont(font)
        self.labelSupervisedBy.setStyleSheet("color: #3b5998;")
        self.labelSupervisedBy.setText("Encadrer par : Pr JILBAB ABDELILAH")
        self.footerLayout.addWidget(self.labelSupervisedBy)
        
        self.verticalLayout.addWidget(self.footer)

        self.retranslateUi(TelecomSum)
        QtCore.QMetaObject.connectSlotsByName(TelecomSum)

        # Connecter le bouton Start à la fonction pour ouvrir une nouvelle fenêtre
        self.startButton.clicked.connect(self.openDataWindow)

    def retranslateUi(self, TelecomSum):
        _translate = QtCore.QCoreApplication.translate
        TelecomSum.setWindowTitle(_translate("CTN", "Home-Page"))

    def initComponents(self):
        self.data = QtWidgets.QWidget()
        self.datanew = application.Ui_Form()
        self.datanew.setupUi(self.data)
    #Méthode pour ouvrir une nouvelle fenêtre:
    def openDataWindow(self):
        self.data.show()
#Exécution principale de l'application:
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    TelecomSum = QtWidgets.QDialog()
    ui = Ui_TelecomSum()
    ui.setupUi(TelecomSum)
    TelecomSum.show()
    sys.exit(app.exec_())




