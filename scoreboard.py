from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        with open("highscore_record.txt") as file:
            self.highscore=int(file.read())
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0,270)
        self.update_score()


    def update_score(self):
        self.clear()
        self.write(f"Score:{self.score},Highscore= {self.highscore}", align="center", font=("courier", 24, "normal"))


    def increase_score(self):
        self.score += 1
        self.update_score()

    def reset(self):
        if self.highscore<self.score:
            self.highscore=self.score
            with open("highscore_record.txt",mode="w") as file:
                file.write(f"{self.highscore}")


        self.score=0
        self.update_score()