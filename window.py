WINDOW_TITLE = "Snake"
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
WINDOW_STARTING_X = 50
WINDOW_STARTING_Y = 20
WINDOW_COLOR = "black"


def setup_screen(screen):
    screen.bgcolor(WINDOW_COLOR)
    screen.title(WINDOW_TITLE)
    screen.setup(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_STARTING_X, WINDOW_STARTING_Y)
    screen.tracer(0)
