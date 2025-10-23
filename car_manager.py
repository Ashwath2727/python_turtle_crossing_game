import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager():

    def __init__(self):
        self.cars = []
        self.car_speed = STARTING_MOVE_DISTANCE


    def create_car(self):
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            new_car = Turtle("square")
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.penup()
            new_car.color(random.choice(COLORS))

            random_y = random.randint(-250, 250)
            new_car.goto(300, random_y)

            self.cars.append(new_car)

    def move_cars(self):
        for car in self.cars:
            car.backward(self.car_speed)

    def level_up(self):
        self.car_speed += MOVE_INCREMENT



# class CarManager():
#
#     def __init__(self):
#         self.cars = []
#         self.create_cars()
#
#     def create_cars(self):
#
#         for i in range(0, 30):
#             new_car = Turtle("square")
#             new_car.shapesize(stretch_wid=1, stretch_len=2)
#             new_car.color(random.choice(COLORS))
#             new_car.penup()
#             x_position = -280 + (100 * random.randint(5, 10))
#             y_position = -240 + (80 * random.randint(0, 5))
#             new_car.goto(x_position, y_position)
#
#             self.cars.append(new_car)
#
#
#     def move(self):
#
#         for car in self.cars:
#             if car.xcor() < -290:
#                 car.setx(290)
#
#             car.forward(MOVE_INCREMENT * -1)
