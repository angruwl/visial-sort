import sys
from PyQt5.QtWidgets import QApplication
from main_window import MainWindow

if __name__=="__main__":
    app=QApplication(sys.argv) #создание главного объекта приложения
    window=MainWindow()
    window.show()
    sys.exit(app.exec_()) #окно зависает в ожидании действий пользователч
