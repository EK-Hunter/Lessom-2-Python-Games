import pygame
HEIGHT = 500
WIDTH = 500
screen = pygame.display.set_mode((WIDTH,HEIGHT))
title = pygame.display.set_caption("my circle")
BLUE = (0,0,128)
WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
screen.fill(WHITE)
pygame.display.update()

class my_circle():
    def __init__(self,color,pos,radius,width):
        self.circle_clr = color
        self.circle_pos = pos
        self.circle_rad = radius
        self.circle_wid= width
        self.circle_surface = screen

    def draw(self):
        pygame.draw.circle(self.circle_surface,
                           self.circle_clr,
                           self.circle_pos,
                           self.circle_rad,
                           self.circle_wid
                           )

    def grow(self,r):
        self.circle_rad = self.circle_rad + r
        self.Drawcircle = pygame.draw.circle(self.circle_surface,
                           self.circle_clr,
                           self.circle_pos,
                           self.circle_rad,
                           self.circle_wid
                           )
pos = (250,250)
r = 40
wid = 5
red_circle = my_circle(RED,pos,r+20,wid)

green_circle = my_circle(GREEN,pos,r+40,wid)

blue_circle = my_circle(BLUE,pos,r+60,wid)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()


        if event.type == pygame.MOUSEBUTTONDOWN:
            red_circle.draw()
            green_circle.draw()
            blue_circle.draw()
            pygame.display.update()

        elif event.type == pygame.MOUSEBUTTONUP:
            red_circle.grow(5)
            green_circle.grow(4)
            blue_circle.grow(3)
            pygame.display.update()

        elif event.type == pygame.MOUSEMOTION:
            pos = pygame.mouse.get_pos()
            # to trace current mouse positions
            g_circle = my_circle(GREEN,pos,7,0)
            g_circle.draw()
            pygame.display.update()
    