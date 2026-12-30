from code.Const import ENTITY_SCORE, ENTITY_SPEED
from code.entity import Entity

class Coin(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.score = ENTITY_SCORE[self.name]
        self.speed = ENTITY_SPEED[self.name]

    def move(self):
        self.rect.centerx -= self.speed
