import pygame

screen = pygame.display.set_mode((600,600))

RED = (255,0,0)
BLUE = (0,0,255)
GREEN = (0,255,0)
BLACK = (0,0,0)
WHITE = (255,255,255)

screen.fill(WHITE)

class Rect:
    def __init__(self, color, dimensions):
        self.rect_surf =  screen
        self.rect_color = color
        self.rect_dimensions = dimensions

    def draw(self):
        self.draw_rect = pygame.draw.rect(
        self.rect_surf,
        self.rect_color,
        self.rect_dimensions)


#creating Instances object of Rect() class 
GREEN_Rect = Rect(GREEN ,(50,20,100,100))
BLACK_Rect = Rect(BLACK ,(150,120,200,120))
GREEN_Rect = Rect(GREEN ,(50,20,100,100))




running = True
while running: # infinite while loop
  GREEN_Rect.draw()
  BLACK_Rect.draw()
  pygame.display.update()
  for event in pygame.event.get():
      if event.type == pygame.QUIT:
          running = False