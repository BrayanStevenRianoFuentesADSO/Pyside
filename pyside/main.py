from PySide6.QtWidgets import QApplication, QWidget

app=QApplication([])

window=QWidget()

window.show()

print("antes del bucle de eventos")

app.exec()

print("despues del bucle de eventos")