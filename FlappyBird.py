import pygame
import random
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
game_over = False
score = 0

class Bird(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.images = [flappy_img,flappy_up_img,flappy_up_img]
        self.index = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocity = 0
        self.counter = 0

    def update(self):
        self.counter += 1
        if self.counter == 5:
            if self.velocity <5:
                self.velocity += 0.1
            self.rect.y += self.velocity
            if pygame.mouse.get_pressed()[0] and game_over == False:
                self.velocity = -5
            self.counter = 0 
            self.index += 1
            if self.index == 3:
                self.index = 0
            self.image = self.images[self.index]

bird1 = Bird(150,375)
bird_group = pygame.sprite.Group()
bird_group.add(bird1)
pass_pipe = False

class Pipe(pygame.sprite.Sprite):
    def __init__(self,image,x,y,direction):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        if direction == "up":
            self.image = pygame.transform.flip(self.image,False,True)
            self.rect.bottomleft = (x,y)
        else:    
            self.rect.x = x
            self.rect.y = y
    
    def update(self):
        self.rect.x -= 1
        if self.rect.right < -10:
            self.kill()

pipe_group = pygame.sprite.Group()


while run == True:
    screen.blit(sky_img,(0,0))
    pipe_group.draw(screen)
    screen.blit(ground_img,(0,650))
    bird_group.draw(screen)
    pipe_group.update()
    bird_group.update()

    font = pygame.font.SysFont("Oswald",40)
    text = font.render(f"SCORE: {score}",True,"orange")
    screen.blit(text,(0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    if pygame.time.get_ticks() - last_pipe >= 2000 and game_over == False:
        variance = random.randint(-175,175)
        pipe_top = Pipe(pipe_img,864,275 + variance,"up")
        pipe_bottom = Pipe(pipe_img,864,475 + variance,"down")
        pipe_group.add(pipe_top)
        pipe_group.add(pipe_bottom)
        last_pipe = pygame.time.get_ticks()
    
    if len(pipe_group) > 0:
        if pygame.sprite.groupcollide(pipe_group,bird_group,False,False):
            game_over = True

    if bird1.rect.left >= pipe_group.sprites()[0].rect.left and bird1.rect.left < pipe_group.sprites()[0].rect.right and pass_pipe == False and game_over == False:
        pass_pipe = True
    
    if bird1.rect.left > pipe_group.sprites()[0].rect.right and pass_pipe == True:
        score += 1
        pass_pipe = False


    if bird1.rect.y >= 620:
        game_over = True
        bird1.rect.y = 620
        
    if game_over == True:
        font = pygame.font.SysFont("Oswald",90)
        text = font.render("!GAME OVER!",True,"red")
        screen.blit(text,(230,375))

    pygame.display.update()
