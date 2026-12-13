import pygame,time,random
pygame.init()
game_active = False
add = True
clock = pygame.time.Clock()
screen = pygame.display.set_mode([800,450])

pygame.display.set_caption("Jumpping Birds")

background = pygame.image.load("C:/Users/Admin/Desktop/2D/Samples/colored_desert.png")
background = pygame.transform.smoothscale(background,(800,450)).convert_alpha()


obstacal = pygame.image.load("C:/Users/Admin/Desktop/2D/Enemy sprites/snakeLava.png").convert_alpha()
obstacalrect = obstacal.get_rect(midbottom = (800,450))#位置定速后移
obstacal2 =pygame.image.load("C:/Users/Admin/Desktop/2D/Enemy sprites/snakeLava_ani2.png").convert_alpha()
obstacalrect2 = obstacal2.get_rect(midtop = (900,0))#位置定速后移

player = pygame.image.load("C:/Users/Admin/Desktop/2D/Alien sprites/alienBeige_badge1.png").convert_alpha()
playerrect = player.get_rect(center = (50,225))
playergravity = 0
score = 0
running = True

while running:
    if game_active == True:
       

        clock.tick(60)
        screen.blit(background,(0,0))
        screen.blit(player,playerrect)
        screen.blit(obstacal,obstacalrect)
        screen.blit(obstacal2,obstacalrect2)
        obstacalrect.left = obstacalrect.left - 6
        obstacalrect2.left = obstacalrect2.left - 6
        if obstacalrect.right < 0 :
            obstacalrect.left = 800
            add = True
        if obstacalrect2.right < 0 :
            obstacalrect2.left = 800
            add = True
            x=random.randint(30,300)
            obstacalrect2.left = obstacalrect.left + x
    
        playergravity = playergravity + 1                     #模拟重力行为
        playerrect.bottom = playergravity +playerrect.bottom

        if playerrect.bottom > 450:
            playerrect.bottom = 450
            playergravity = 0
        if playerrect.top < 0:                #玩家位置边界判定
            playerrect.top = 0
        if playerrect.right > obstacalrect.left and add == True:
            score = score + 1
            add = False

        if playerrect.colliderect(obstacalrect) or playerrect.colliderect(obstacalrect2):
            add = False
            game_active =False
        score_text = pygame.font.Font(None,50)
        score_surf = score_text.render(f"{score}",False,(64,64,64))
        screen.blit(score_surf,(50,30))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running =False
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    playergravity = -10
                    # print(playerrect.bottom)
                    # print(playergravity)
        
        
    else:
        # time.sleep(3)
      
        add = True
        screen.blit(background,(0,0))
        screen.blit(player,playerrect)

        text1 = pygame.font.Font(None,50)
        text_surf1 = text1.render("Press to start",False,(64,64,64))
        rect1 = text_surf1.get_rect(midbottom =(400,50))


        
        text2 = pygame.font.Font(None,50)
        text_surf2 = text2.render("Recent score:",False,(64,64,64))
        rect2 = text_surf2.get_rect(midbottom = (300,100))

        text3 = pygame.font.Font(None,50)
        text_surf3 = text3.render(f"{score}",False,(64,64,64))
        rect3 = text_surf3.get_rect(midbottom = (450,100))


        screen.blit(text_surf1,rect1)
        screen.blit(text_surf2,rect2)
        screen.blit(text_surf3,rect3)
       
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN :
                score = 0
                obstacalrect.left = 800
                obstacalrect2.left =900
                playerrect.center = (50,225)
                game_active = True
            if event.type == pygame.QUIT:
                running =False
                pygame.quit()

        pygame.display.update()

        