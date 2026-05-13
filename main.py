import sys
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QPainter, QColor

window_dimensions =[800, 800]
square_size = 40

class Snake_Game(QWidget):
    def __init__(self):
        super().__init__()
        self.playingFieldCoordinates = list()
        self.head_rotation_angles = {"Up": 270, "Down": 90, "Left": 180, "Right": 0}
        self.currentDirection = "Right"

        self.initUI()
        #after initUI cause window size
        self.snake = [(self.width() // 2, self.height() // 2), (400,360), (360,360), (320,360)] #[0] = head, [1..] body (x,y) for each

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.no_direction_change_during_timer)
        self.timer.start(1000)

    def paintEvent(self, event):
        painter = QPainter(self)
        
        self.drawPlayingField(painter)

        self.drawSnake(painter)

    def keyPressEvent(self, event):
        match event.key():
            case Qt.Key_W:
                if self.currentDirection == "Down":
                    return
                self.currentDirection = "Up"
            case Qt.Key_A:
                if self.currentDirection == "Right":
                    return
                self.currentDirection = "Left"
            case Qt.Key_S:
                if self.currentDirection == "Up":
                    return
                self.currentDirection = "Down"
            case Qt.Key_D:
                if self.currentDirection == "Left":
                    return  
                self.currentDirection = "Right"  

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

    def no_direction_change_during_timer(self):
        head_direction = self.getHeadDirection()

        head_location = self.snake[0]

        match head_direction:
            case "Up":
                self.snake[0] = (self.snake[0][0], self.snake[0][1] - square_size)          
            case "Down":
                self.snake[0] = (self.snake[0][0], self.snake[0][1] + square_size)  
            case "Left":
                self.snake[0] = (self.snake[0][0] - square_size, self.snake[0][1])  
            case "Right":
                self.snake[0] = (self.snake[0][0] + square_size, self.snake[0][1]) 

        prev_part_x = head_location[0]
        prev_part_y = head_location[1]
        for i in range (1, len(self.snake)):
            current_part_pos = self.snake[i]
            self.snake[i] = (prev_part_x, prev_part_y)
            prev_part_x = current_part_pos[0]
            prev_part_y = current_part_pos[1]       

        self.update()


    def initUI(self):
        self.resize(*window_dimensions)

        self.playingFieldCoordinates = [(x,y) 
                                        for x in range(0, min(self.width(), self.height()), 40)
                                        for y in range(0, min(self.width(), self.height()), 40)]
        
    def getHeadDirection(self):
        return self.currentDirection # testing
        

def main():
    app = QApplication(sys.argv)
    snake_game = Snake_Game()
    snake_game.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()