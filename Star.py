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
        number += 1
    #lines
    for line in lines:
        screen.draw.line(line[0],line[1],color = "white")
    #time
    if next_satellite < number_of_satellites:
        total_time = time () - start_time
        screen.draw.text(
            str(round(total_time,1)),
            (10,10),
            fontsize = 30
        )
    else:
        screen.draw.text(
            str(round(total_time,1)),
            (10,10),
            fontsize = 30
        )


def update():
    pass
#click
def on_mouse_down(pos):
    global next_satellite,lines
    if next_satellite < number_of_satellites:
        if Satellite[next_satellite].collidepoint(pos):
            if next_satellite:
                lines.append((Satellite[next_satellite-1].pos , Satellite[next_satellite].pos))
            next_satellite+=1
        else:
            lines = []
            next_satellite = 0




Create_sat()


pgzrun.go()
