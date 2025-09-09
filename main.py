import time
from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import ScoreBoard
from level import Level
from window import setup_screen

screen = Screen()
setup_screen(screen)

snake = Snake()
food = Food()
score_board = ScoreBoard()
level = Level()


screen.onkey(snake.right, "d")
screen.onkey(snake.up, "w")
screen.onkey(snake.left, "a")
screen.onkey(snake.down, "s")

screen.onkey(snake.right, "Right")
screen.onkey(snake.up, "Up")
screen.onkey(snake.left, "Left")
screen.onkey(snake.down, "Down")

level.set_level(screen)
screen.listen()


def wait():
    time.sleep(1)


def game():
    screen.update()
    snake.move()
    if snake.is_eating(food):
        snake.ate_food()
        food.next()
        score_board.increase_score()
    if snake.hit_the_wall() or snake.crash():
        wait()
        snake.refresh()
        score_board.refresh()
    screen.ontimer(game, level.get_speed())


game()
screen.exitonclick()
