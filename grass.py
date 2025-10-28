from pico2d import load_image
import game_world
import grass


class Grass:
    def __init__(self):
        self.x = 400
        self.y = 30
        self.depth = 0
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(self.x, self.y)
        if self.depth == 2:
            self.image.draw(self.x, self.y-30)

    def update(self):
        pass
