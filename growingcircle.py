import pygame
screen = pygame.display.set_mode((700,700))
screen.fill(("BLUE"))
GREEN = (0,255,0)
BLACK = (0,0,0)
WHITE = (255,255,255)
YELLOW = (255,255,0)


pygame.display.update()


class Circle():
    def __init__(self,color,pos,radius,width):
        self.circle_clr = color
        self.circle_post = pos
        self.circle_rad = radius
        self.circle_wid = width
        self.circle_surface = screen

    def draw(self):
        self.Draw_Circle = pygame.draw.circle(self.circle_surface,
                                              self.circle_clr,
                                              self.circle_post,
                                              self.circle_rad,
                                              self.circle_wid)

#creating objects
circle_1 = Circle(GREEN,(300,300),30,0) # 0 on radius to fill the colour inside 
circle_2 = Circle(BLACK,(500,100),50,0)
circle_3 = Circle(YELLOW,(100,500),70,0)



running = True

while running:

    circle_1.draw()
    circle_2.draw()
    circle_3.draw()
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
