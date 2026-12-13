import pygame,random
pygame.init()
screen = pygame.display.set_mode([800,450])
screen.fill([0,0,0])
class ball(pygame.sprite.Sprite):       #用SPRITE类简化代码
    def __init__(self,x,y,speed):
        super().__init__()
        self.image = pygame.image.load("C:/Users/Admin/Desktop/2D/Enemy sprites/ghost.png").convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
        self.speed = speed
    def move(self):
        self.rect = self.rect.move(self.rect)
        if self.rect.left < 0 or self.rect.right > 800 : self.speed[0] = -self.speed[0]
        if self.rect.top < 0 or self.rect.bottom >450 : self.speed[1] = -self.speed[1]
group = pygame.sprite.Group()
x_speed = 2
y_speed = 2
# x_speed = random.choice([-2,2])
# y_speed = random.choice([-2,2])
for i in range(1,6):
    for u in range(1,6):
        group.add(ball(u*100,i*90,speed=[x_speed,y_speed]))
running = True
while running:
    group.update()
    group.draw(screen)
    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
