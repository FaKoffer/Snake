import sys
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QPainter, QColor
from enum import Enum

window_dimensions =[800, 800]
square_size = 40
class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)
key_to_direction = {
    Qt.Key_W: Direction.UP,
    Qt.Key_S: Direction.DOWN,
    Qt.Key_A: Direction.LEFT,
    Qt.Key_D: Direction.RIGHT,
}
OPPOSITES = {
    Direction.UP: Direction.DOWN,
    Direction.DOWN: Direction.UP,
    Direction.LEFT: Direction.RIGHT,
    Direction.RIGHT: Direction.LEFT,
}

class Snake():
    def __init__(self):
        self.body = [(200,200), (160,200), (160,160), (160,120)] #[0] = head, [1..] body (x,y) for each
        self.currentDirection = Direction.RIGHT
        self.pendingDirection = Direction.RIGHT

    def new_direction(self, event):
        new_direction = key_to_direction.get(event.key())
        if new_direction is None:
            return
        self.pendingDirection = new_direction

    def move(self):
        if not OPPOSITES.get(self.currentDirection) == self.pendingDirection:
            self.currentDirection = self.pendingDirection

        head_location_x, head_location_y = self.body[0]
        dx, dy = self.currentDirection.value

        new_head = head_location_x + dx * square_size, head_location_y + dy * square_size

        self.body = [new_head] + self.body[:-1]
        # prev_part_x = head_location_x
        # prev_part_y = head_location_y
        # for i in range (1, len(self.snake)):
        #     current_part_pos = self.snake[i]
        #     self.snake[i] = (prev_part_x, prev_part_y)
        #     prev_part_x = current_part_pos[0]
        #     prev_part_y = current_part_pos[1]       
    

class Snake_Game(QWidget):
    def __init__(self):
        super().__init__()
        self.head_rotation_angles = {Direction.UP: 270, Direction.DOWN: 90, Direction.LEFT: 180, Direction.RIGHT: 0}

        self.initUI()
        #after initUI cause window size
        self.snake = Snake()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.move_one_step_forward)
        self.timer.start(1000)

    def paintEvent(self, event):
        painter = QPainter(self)
        
        self.drawPlayingField(painter)
        self.drawSnake(painter)

    def keyPressEvent(self, event):
        self.snake.new_direction(event)

        # match event.key():
        #     case Qt.Key_W:
        #         if self.currentDirection == Directions.DOWN:
        #             return
        #         self.currentDirection = Directions.UP
        #     case Qt.Key_A:
        #         if self.currentDirection == Directions.RIGHT:
        #             return
        #         self.currentDirection = Directions.LEFT
        #     case Qt.Key_S:
        #         if self.currentDirection == Directions.UP:
        #             return
        #         self.currentDirection = Directions.DOWN
        #     case Qt.Key_D:
        #         if self.currentDirection == Directions.LEFT:
        #             return  
        #         self.currentDirection = Directions.RIGHT  

    def drawPlayingField(self, painter):
        
        for x in range(0, self.width() - square_size + 1, square_size):
            for y in range(0, self.height() - square_size + 1, square_size):
                painter.drawRect(x, y, square_size, square_size)

        # for (x,y) in self.playingFieldCoordinates:
        #     painter.drawRect(x, y, square_size, square_size)

    def drawSnake(self, painter):

        #draw Snake Head
        direction = self.snake.currentDirection
        snake_head = self.snake.body[0]
        snake_body = self.snake.body[1:]

        painter.save()

        painter.translate(snake_head[0] + square_size/2, snake_head[1] + square_size/2)  # move origin to center
        painter.rotate(self.head_rotation_angles.get(direction))                               # rotate around center

        painter.setBrush(QColor("green"))
        painter.drawRect(- square_size // 2, - square_size // 2, square_size, square_size)
        painter.setBrush(QColor("white"))
        painter.setPen(QColor("black"))
        # draw the eyes
        painter.drawEllipse(- square_size // 2 + square_size * 3 // 4, 
                            - square_size // 2 + square_size * 1 // 4, 
                            square_size // 4 - 2, 
                            square_size // 4 - 2)
        painter.drawEllipse(- square_size // 2 + square_size * 3 // 4, 
                            - square_size // 2 + square_size * 3 // 4 - square_size // 4 - 2, 
                            square_size // 4 - 2, 
                            square_size // 4 - 2)
        
        painter.restore()

        #draw snake body
        painter.setBrush(QColor("green"))
        for (snake_x, snake_y) in snake_body:
            painter.drawRect(snake_x, snake_y, square_size, square_size)

    def move_one_step_forward(self):
        self.snake.move()
        self.update()

    def initUI(self):
        self.resize(*window_dimensions)
        

def main():
    app = QApplication(sys.argv)
    snake_game = Snake_Game()
    snake_game.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()