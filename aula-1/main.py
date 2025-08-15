import sys

from PySide6.QtWidgets import QApplication, QPushButton

app = QApplication(sys.argv)

botao = QPushButton("Botão Teste")
botao.setStyleSheet("font-size: 40px")
botao.show()

app.exec()