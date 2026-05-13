import sys
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QPainter, QPen, QColor

window_dimensions =[800, 800]
square_size = 40

class Snake_Game(QWidget):
    def __init__(self):
        super().__init__()
        self.playingFieldCoordinates = list()
        self.snake = [(200,200), (200,160), (160,160), (120,160)] #[0] = head, [1..] body (x,y) for each
        self.head_rotation_angles = {"Up": 270, "Down": 90, "Left": 180, "Right": 0}

        self.initUI()

    def paintEvent(self, event):
        painter = QPainter(self)
        
        self.drawPlayingField(painter)

        self.drawSnake(painter)

    def drawPlayingField(self, painter):
        
        for (x,y) in self.playingFieldCoordinates:
            painter.drawRect(x, y, square_size, square_size)

        """for i in range(0, min(self.width(), self.height()), 40):
            painter.drawLine(0, i, self.width(), i)
            painter.drawLine(i, 0, i, self.height())"""

    def drawSnake(self, painter):

        #draw Snake Head
        direction = self.getHeadDirection()

        painter.save()

        painter.translate(self.snake[0][0] + square_size/2, self.snake[0][1] + square_size/2)  # move origin to center
        painter.rotate(self.head_rotation_angles.get(direction))                               # rotate around center

        painter.setBrush(QColor("green"))
        painter.drawRect(- square_size // 2, - square_size // 2, square_size, square_size)
        painter.setBrush(QColor("white"))
        painter.setPen(QColor("black"))
        painter.drawEllipse(- square_size // 2 + square_size * 3 // 4, 
                            - square_size // 2 + square_size * 1 // 4, 
                            square_size // 4 - 2, 
                            square_size // 4 - 2)
        painter.drawEllipse(- square_size // 2 + square_size * 3 // 4, 
                            - square_size // 2 + square_size * 3 // 4 - square_size // 4 - 2, 
                            square_size // 4 - 2, 
                            square_size // 4 - 2)
        
        painter.restore()

        for (snake_x, snake_y) in self.snake[1:]:
            painter.setBrush(QColor("green"))
            painter.drawRect(snake_x, snake_y, square_size, square_size)


    def initUI(self):
        self.resize(*window_dimensions)

        self.playingFieldCoordinates = [(x,y) 
                                        for x in range(0, min(self.width(), self.height()), 40)
                                        for y in range(0, min(self.width(), self.height()), 40)]
        
    def getHeadDirection(self):
        return "Down" # testing
        

def main():
    app = QApplication(sys.argv)
    snake_game = Snake_Game()
    snake_game.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()