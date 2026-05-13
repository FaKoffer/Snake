import sys
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QPainter

def Snake_game(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

def initUI():
    pass

def main():
    app = QApplication(sys.argv)
    snake_game = Snake_game()
    snake_game.show()
    sys.exit(app.exec_())

if __name__ == "___main___":
    main()