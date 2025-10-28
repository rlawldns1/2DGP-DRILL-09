from pico2d import load_image


class Grass:
    def __init__(self):
        self.x = 400
        self.y = 30
        self.depth = 0
        self.image = load_image('grass.png')

    def draw(self):
        if self.depth == 2:
            self.image.draw(self.x, self.y-20)
        else:
            self.image.draw(self.x, self.y)

    def update(self):
        pass
