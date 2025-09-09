class Level:
    def __init__(self):
        self.level = 0
        self.speed = 0

    def set_level(self, screen):
        while not self.level:
            self.level = screen.numinput("Speed level", "choose from 1 to 5", 3, 1, 5)
            if self.level == 1:
                self.speed = 250
            elif self.level == 2:
                self.speed = 200
            elif self.level == 3:
                self.speed = 150
            elif self.level == 4:
                self.speed = 100
            else:
                self.speed = 50

    def get_speed(self):
        return self.speed
