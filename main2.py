import pygame,sys,time


pygame.init()
pygame.key.stop_text_input()
screen = pygame.display.set_mode((800,450))
clock = pygame.time.Clock()#限制帧率
game_state = True


icon = pygame.image.load("C:/Users/Admin/Desktop/2D/PNG/castle_beige.png")#改图标
pygame.display.set_icon(icon)

pygame.display.set_caption("Adventure")#做标题



background = pygame.image.load("C:/Users/Admin/Desktop/2D/pictures/back.png")
background = pygame.transform.smoothscale(background,((800,450))).convert_alpha()#背景加载



enemy = pygame.image.load("C:/Users/Admin/Desktop/2D/Enemy sprites/ghost.png").convert_alpha()
enemyrect = enemy.get_rect(bottomright = (800,450))#敌人初始化


player = pygame.image.load("C:/Users/Admin/Desktop/2D/Alien sprites/alienBeige.png").convert_alpha()
playerrect = player.get_rect(midbottom =(80,450))#玩家初始化


player_gravity = 0
score = 0
add_score = True


running = True
while running:

    for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_w and playerrect.bottom == 450:
                        player_gravity = -20
                    # if event.key == pygame.K_d:
                    #     playerrect.left = playerrect.left + 10
                    # if event.key == pygame.K_a :
                    #     playerrect.left = playerrect.left - 10
    
    if game_state == True:
        clock.tick(60)

        screen.blit(background,(0,0))                  #背景每次循环最先写，覆盖上一帧，避免重影

        mainword = pygame.font.Font(None,50)#文本类贴图
        text = mainword.render("My game",True,(64,64,64))
        text_rect = text.get_rect(midbottom = (400,80))            #这一类都是不动的
        pygame.draw.rect(screen,"#c0e8ec",text_rect)
        pygame.draw.rect(screen,"#c0e8ec",text_rect,20)
        screen.blit(text,text_rect)#标题及文本

        if playerrect.right > enemyrect.left and add_score == True:
            score = score + 1
            add_score = False

        scoreblank = pygame.font.Font(None,50)
        score_surf = scoreblank.render(f"{score}",False,"purple")
        score_rect = score_surf.get_rect(topleft = (10,10))
        screen.blit(score_surf,score_rect)

       
        screen.blit(enemy,enemyrect)                   #这两个会动
        screen.blit(player,playerrect)                 #这两个会动

        if playerrect.colliderect(enemyrect) == True:
                        #print("collision")
                        enemyrect.right = 800
                        game_state = False
                        # print(enemyrect,game_state)



    
        enemyrect.right = enemyrect.right - 4
        if enemyrect.left < -enemy.get_width():
            enemyrect.left = 800
            add_score = True


        key = pygame.key.get_pressed()
        if key[pygame.K_d] == True:
             playerrect.left = playerrect.left + 2
        if key[pygame.K_a]:
             playerrect.left = playerrect.left - 2


        player_gravity = player_gravity + 0.85
        playerrect.bottom = playerrect.bottom + player_gravity
        if playerrect.bottom > 450:
            playerrect.bottom = 450
            player_gravity = 0
        if playerrect.y < 0:
            playerrect.y = 0
        pygame.display.update()
        
         
    else: 
        score = 0
        add_score =True
       
        clock.tick(60)
        
        screen.blit(background,(0,0))                  #背景每次循环最先写，覆盖上一帧，避免重影
        screen.blit(enemy,enemyrect)                   #这两个会动
        playerrect.left = 80                 #这两个会动
        screen.blit(player,playerrect)
        
        mainword = pygame.font.Font(None,50)#失败文本类贴图
        text = mainword.render("Press any key to restart.",True,(64,64,64))
        text_rect = text.get_rect(midbottom = (400,80))
        pygame.draw.rect(screen,"#c0e8ec",text_rect)
        pygame.draw.rect(screen,"#c0e8ec",text_rect,20)
        screen.blit(text,text_rect)#标题及文本

        
        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                game_state = True
                screen.blit(player,(20,450)) 

        pygame.display.update()    
pygame.quit()

