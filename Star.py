import pgzrun
from time import time
from random import randint

WIDTH = 800
HEIGHT = 490

Satellite = []
lines = []
next_satellite = 0
number_of_satellites = 10

start_time = 0 
end_time = 0
total_time = 0




def Create_sat():
    global start_time
    for count in range (0,number_of_satellites):
        sat = Actor("satellite")
        sat.pos=(randint(50,WIDTH-50),randint(50,HEIGHT-50))
        Satellite.append(sat)
        start_time = time()

def draw():
    global total_time
    screen.blit("nightlight",(0,0))
    number = 1
    for sat in Satellite:
        screen.draw.text(
            str(number),
            (sat.pos[0]+15,sat.pos[1]+9)
        )
        sat.draw()


def update():
    pass


Create_sat()


pgzrun.go()