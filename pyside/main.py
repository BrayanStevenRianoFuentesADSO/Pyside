from PySide6.QtWidgets import QApplication, QWidget

app=QApplication([])

window=QWidget()

window.setWindowTitle("Este es el titulo")
window.resize(800,500)
window.setMinimumSize(400,300)
window.setMaximumSize(1200,800)
window.setFixedSize(800,500)


window.show()

print("antes del bucle de eventos")

app.exec()

print("despues del bucle de eventos")