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
    uy = ball.vy  #current vertical velocity of ball
    ball.vy += GRAVITY*dt
    ball.y +=(uy + ball.vy) * 0.5 * dt
    if ball.y > HEIGHT - ball.radius:
        ball.y = HEIGHT - ball.radius
        ball.vy = -ball.vy * 0.9
    ball.x += ball.vx * dt
    if ball.x > WIDTH - 50 or ball.x < 50:
        ball.vx = -ball.vx
def on_key_down(key):
    if key == keys.SPACE:
        ball.vy = -900











pgzrun.go()
