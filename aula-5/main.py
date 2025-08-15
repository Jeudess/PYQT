import sys
from PySide6.QtWidgets import QMainWindow, QPushButton, QGridLayout, QWidget, QApplication

class myWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.centralWidget = QWidget()
        self.setCentralWidget(self.centralWidget)
        self.setWindowTitle("Janela teste")

        self.gridLayout = QGridLayout()
        self.centralWidget.setLayout(self.gridLayout)

        self.status_bar = self.statusBar()
        self.status_bar.showMessage("App Iniciado")

        self.botoes = []
        
        for i in range(3):
            botao = self.makeButton(f"Botão {i+1}")
            self.botoes.append(botao)
            self.gridLayout.addWidget(botao)
            botao.clicked.connect(lambda _, x=i: self.buttonClicked(x))

        self.menu = self.menuBar()
        self.primeiro_menu = self.menu.addMenu("Menu")
        self.primeira_acao = self.primeiro_menu.addAction("Ação 1")
        self.primeira_acao.triggered.connect(self.menuClickado)

    def makeButton(self, text: str):
        button = QPushButton(text)
        button.setStyleSheet("font-size: 80px")
        return button
    
    def buttonClicked(self, index):
        self.status_bar.showMessage(f"Botão {index+1} pressionado")

    def menuClickado(self):
        self.status_bar.showMessage("Ação 1 clicakda")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    mainWindow = myWindow()
    mainWindow.show()
    app.exec()
