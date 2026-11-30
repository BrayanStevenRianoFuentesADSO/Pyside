from PySide6.QtWidgets import QApplication, QWidget, QLabel

app = QApplication([])

window = QWidget()
window.setWindowTitle("Aprendiendo widgets")
window.resize(800, 500)
window.setMinimumSize(400, 300)

label = QLabel("Hola, mundo", window)

window.show()

app.exec()