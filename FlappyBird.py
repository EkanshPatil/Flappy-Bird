import pygame
pygame.init()

WIDTH = 864
HEIGHT = 750
TITLE = "Flappy Bird"

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)

sky_img = pygame.image.load("sky.png")
ground_img = pygame.image.load("ground.png")
pipe_img = pygame.image.load("pipe.png")
flappy_down_img = pygame.image.load("flappydown.png")
flappy_img = pygame.image.load("flappy.png")
flappy_up_img = pygame.image.load("flappyup.png")

run = True
pipe_delay = 3000
last_pipe = pygame.time.get_ticks()- pipe_delay


class Bird(pygame.sprite.Sprite):
    def __init__(self,image,x,y):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
bird1 = Bird(flappy_img,150,375)
bird_group = pygame.sprite.Group()
bird_group.add(bird1)

class Pipe(pygame.sprite.Sprite):
    def __init__(self,image,x,y,direction):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        if direction == "up":
            pass
        else:
            pass            
        self.rect.x = x
        self.rect.y = y
    
    def update(self):
        self.rect.x -= 1

pipe1 = Pipe(pipe_img,400,375)
pipe_group = pygame.sprite.Group()
pipe_group.add(pipe1)

while run == True:
    screen.blit(sky_img,(0,0))
    pipe_group.draw(screen)
    screen.blit(ground_img,(0,650))
    bird_group.draw(screen)
    pipe_group.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    if pygame.time.get_ticks() - last_pipe >= 3000:
        pipe_top = Pipe(pipe_img,864,275)
        pipe_bottom = Pipe(pipe_img,864,375)
        pipe_group.add(pipe_top)
        pipe_group.add(pipe_bottom)
        last_pipe = pygame.time.get_ticks()
    pygame.display.update()