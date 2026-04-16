import pygame

pygame.init()

WIDTH = 600
HEIGTH = 600

screen=pygame.display.set_mode((WIDTH,HEIGTH))

#rect class
class Rect:
    def __init__(self,x,y,width,length,color,):
        self.x = x
        self.y = y
        self.length = length
        self.width = width
        self.color = color
        self.dim = (self.x,self.y,self.width,self.length)
        self.screen = screen
    
    def draw(self):
        pygame.draw.rect(self.screen,self.color,self.dim)

house_base = Rect(200,200,300,200,"maroon")
door = Rect(350,340,30,60,"brown")
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()

    screen.fill("white")
    house_base.draw()
    door.draw()
    pygame.draw.polygon(screen,"dark grey",[(200,200),(350,100),(500,200)])
    pygame.display.update()

    