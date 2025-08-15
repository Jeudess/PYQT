import sys

from PySide6.QtWidgets import QApplication, QPushButton, QWidget, QVBoxLayout

app = QApplication(sys.argv)

botao1 = QPushButton("Botão Teste")
botao1.setStyleSheet("font-size: 40px")

botao2 = QPushButton("Botão 2")
botao2.setStyleSheet("font-size: 40px")

central_widget = QWidget()

layout = QVBoxLayout()
central_widget.setLayout(layout)

layout.addWidget(botao1)
layout.addWidget(botao2)

central_widget.show()
app.exec()