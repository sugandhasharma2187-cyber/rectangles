import pygame

#set dimenstions of screen
screen= pygame.display.set_mode((600,600))

#colours
black=(0,0,0)
white=(255,255,255)
red=(255,0,0)
green=(0,255,0)
blue=(0,0,255)

#fill screen color
screen.fill(white)

#creating class rectangle
#Oops = object oriented programming
class Rect:
    def __init__(self,color,dimensions):#constructor
        self.rect_surface = screen
        self.rect_color = color
        self.rect_dimensions = dimensions

    def draw(self):
        self.Draw_Rect = pygame.draw.rect(self.rect_surface,
                                          self.rect_color,
                                          self.rect_dimensions)

#creating objects/instance of rect class
greenRect = Rect(green,(50,20,100,100))#(x,y,w,h)
redRect = Rect(red,(150,150,120,120))
blueRect = Rect(blue,(250,250,150,150))




running = True
while running:
    greenRect.draw()
    redRect.draw()
    blueRect.draw()

    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        