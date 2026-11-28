import pgzrun,pygame
from random import randint
TITLE = "Flappy ball"
WIDTH = 500
HEIGHT = 500

G = randint(0,255)
R = randint(0,255)
B = randint(0,255)
CLR = R,G,B
GRAVITY = 2000.0 # pixels/s
class Ball:
    
    def __init__(self,initial_x, initial_y):
        self.x = initial_x
        self.y = initial_y
        self.vx = 200 # x direction
        self.vy = 0
        self.radius = 70

    def draw(self):
        pos = (self.x,self.y)
        screen.draw.filled_circle(pos, self.radius,CLR)

# instance/object of ball class
ball = Ball(50,100)


def draw():
    screen.clear()
    ball.draw()

def update(dt): # dt = very small difference
    uy = ball.vy
    ball.vy += GRAVITY*dt