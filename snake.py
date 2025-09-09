from turtle import Turtle

from window import WINDOW_WIDTH, WINDOW_HEIGHT

MOVING_DISTANCE = 20
UNIT_SIZE = 20
UNIT_SHAPE = "square"
UNIT_SHAPE_FACTORS = {"width": 1, "length": 1, "line": 2}
UNIT_COLOR = "yellow"
UNIT_BORDER_COLOR = "red"
UNIT_SPACING = 5
INITIAL_NUMBER_OF_UNITS = 3
DIRECTIONS = {"up": 90, "down": 270, "left": 180, "right": 0}


class Snake:
    def __init__(self):
        self.units = []
        self.refresh()

    def snake(self):
        for _ in range(INITIAL_NUMBER_OF_UNITS):
            self.add_unit()

    def refresh(self):
        for unit in self.units:
            unit.reset()
        self.units.clear()
        self.snake()
        self.head = self.units[0]

    def add_unit(self):
        unit = Turtle(UNIT_SHAPE)
        unit.penup()
        unit.shapesize(
            UNIT_SHAPE_FACTORS["width"],
            UNIT_SHAPE_FACTORS["length"],
            UNIT_SHAPE_FACTORS["line"],
        )
        unit.color(UNIT_BORDER_COLOR, UNIT_COLOR)
        if self.units:
            unit.setposition(self.tail().position())
            unit.setheading(self.tail().heading())
            unit.backward(UNIT_SIZE + UNIT_SPACING)
        self.units.append(unit)

    def move(self):
        for unit_index in range(len(self.units) - 1, 0, -1):
            self.units[unit_index].setposition(self.units[unit_index - 1].position())
            self.units[unit_index].setheading(self.units[unit_index - 1].heading())
        self.head.forward(MOVING_DISTANCE + UNIT_SPACING)

    def hit_the_wall(self):
        return (
            self.head.xcor() < -(WINDOW_WIDTH // 2 - UNIT_SIZE)
            or self.head.xcor() > WINDOW_WIDTH // 2 - UNIT_SIZE
            or self.head.ycor() < -(WINDOW_HEIGHT // 2 - UNIT_SIZE)
            or self.head.ycor() > WINDOW_HEIGHT // 2 - UNIT_SIZE
        )

    def up(self):
        if self.head.heading() != DIRECTIONS["down"]:
            self.head.setheading(DIRECTIONS["up"])

    def down(self):
        if self.head.heading() != DIRECTIONS["up"]:
            self.head.setheading(DIRECTIONS["down"])

    def right(self):
        if self.head.heading() != DIRECTIONS["left"]:
            self.head.setheading(DIRECTIONS["right"])

    def left(self):
        if self.head.heading() != DIRECTIONS["right"]:
            self.head.setheading(DIRECTIONS["left"])

    def tail(self):
        return self.units[-1]

    def ate_food(self):
        self.add_unit()

    def is_eating(self, food):
        # I used < 1 instead of == 0 because of the difference that could be in the floating numbers
        return self.head.distance(food.position()) < 1

    def crash(self):
        crashed = False
        for unit in self.units[1:]:
            if self.head.distance(unit.position()) < UNIT_SIZE:
                crashed = True
                break
        return crashed

        # The following does not work and I do not know the reason:
        # for unit in self.units[1:]:
        #     return self.head.position() == unit.position()
        # return False
