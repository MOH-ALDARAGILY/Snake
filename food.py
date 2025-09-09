import random
from turtle import Turtle
from window import WINDOW_WIDTH, WINDOW_HEIGHT
from snake import UNIT_SIZE, UNIT_SPACING


FOOD_STRETCHING_FACTOR = 0.75
FOOD_COLORS = ["pink", "lawn green", "cyan"]


class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.initiate()
        self.next()

    def initiate(self):
        self.shape("circle")
        self.shapesize(FOOD_STRETCHING_FACTOR, FOOD_STRETCHING_FACTOR)
        self.penup()

    def next(self):
        self.color(random.choice(FOOD_COLORS))
        self.set_position()

    def set_position(self):
        self.setposition(
            random.randrange(
                -(WINDOW_WIDTH // 2 - (UNIT_SIZE + UNIT_SPACING)),
                WINDOW_WIDTH // 2 - (UNIT_SIZE + UNIT_SPACING),
                UNIT_SIZE + UNIT_SPACING,
            ),
            random.randrange(
                -(WINDOW_HEIGHT // 2 - (UNIT_SIZE + UNIT_SPACING)),
                WINDOW_HEIGHT // 2 - (UNIT_SIZE + UNIT_SPACING),
                UNIT_SIZE + UNIT_SPACING,
            ),
        )
