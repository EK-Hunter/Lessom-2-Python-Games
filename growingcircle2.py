import pygame
HEIGHT = 600
WIDTH = 400
screen = pygame.display.set_mode((WIDTH,HEIGHT))
BLUE = (0,0,128)
WHITE = (255,255,255)
RED = (255,0,0)
screen.fill(WHITE)
pygame.display.update()

class Circle:
    def __init__(self,color,pos,radius,width):
        self.circle_clr = color
        self.circle_postn = pos
        self.circle_rad = radius
        self.circle_wid = width
        self.circle_surface = screen

    def draw(self):
        self.DrawCircle = pygame.draw.circle(self.circle_surface,
                                             self.circle_clr,
                                             self.circle_postn,
                                             self.circle_rad,
                                             self.circle_wid
                                             )


    def grow(self,r):
        self.circle_rad = self.circle_rad + r 
        self.DrawCircle = pygame.draw.circle(self.circle_surface,
                                                     self.circle_clr,
                                                     self.circle_postn,
                                                     self.circle_rad,
                                                     self.circle_wid
                                                     )
        
        
    
blue_circle = Circle(BLUE,(300,300),20,0)
red_circle = Circle(RED,(200,309),30,0)


running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        
        
        
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            blue_circle.draw()
            red_circle.draw()


            pygame.display.update()

        elif event.type == pygame.MOUSEBUTTONUP:
            blue_circle.grow(5)
            red_circle.grow(6)
            pygame.display.update()
            


