from turtle import Turtle
import os

import window

TEXT_MARGIN = 60
SCORE_FORMAT = {"font": ("Comic Sans MS", 20, "bold"), "color": "cyan"}
HIGH_SCORE_FORMAT = {
    "alignment": "right",
    "font": ("Comic Sans MS", 20, "bold"),
    "color": "deep pink",
}


class ScoreBoard(Turtle):

    @staticmethod
    def get_high_score():
        file_path = "high_score.txt"
        if os.path.isfile(file_path):
            with open(file_path) as high_score_file:
                _high_score = high_score_file.read()
                if _high_score:
                    return int(_high_score)
        return 0

    @staticmethod
    def update_high_score():
        with open("high_score.txt", "w") as high_score_file:
            high_score_file.write(str(ScoreBoard.High_Score))

    High_Score = get_high_score()

    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.teleport(
            -(window.WINDOW_WIDTH / 2 - TEXT_MARGIN),
            window.WINDOW_HEIGHT / 2 - TEXT_MARGIN,
        )
        self.pencolor(SCORE_FORMAT["color"])
        self.write(f"Score: {self.score}", font=SCORE_FORMAT["font"])
        self.teleport(
            window.WINDOW_WIDTH / 2 - TEXT_MARGIN,
            window.WINDOW_HEIGHT / 2 - TEXT_MARGIN,
        )
        self.pencolor(HIGH_SCORE_FORMAT["color"])
        self.write(
            f"High Score: {ScoreBoard.High_Score}",
            align=HIGH_SCORE_FORMAT["alignment"],
            font=HIGH_SCORE_FORMAT["font"],
        )

    def increase_score(self):
        self.score += 1
        if self.score > ScoreBoard.High_Score:
            ScoreBoard.High_Score = self.score
            ScoreBoard.update_high_score()
        self.update_scoreboard()

    def refresh(self):
        self.score = 0
        self.update_scoreboard()
