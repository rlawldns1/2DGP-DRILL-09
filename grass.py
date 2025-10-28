from pico2d import load_image
import game_world


class Grass:
    def __init__(self):
        self.x = 400
        self.y = 30
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        pass
