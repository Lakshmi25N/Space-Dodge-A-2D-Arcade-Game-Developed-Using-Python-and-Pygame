import pygame
import random

pygame.init()

W,H=500,700
screen= pygame.display.set_mode((W,H))
pygame.display.set_caption("Space Dodge")

clock=pygame.time.Clock()
font=pygame.font.SysFont(None, 36)

WHITE=(255,255,255)
BLACK=(0,0,0)
GREEN=(0,200,0)
RED=(200,0,0)

# Player
px=W//2
py=H-80
pw=50
ph=50
pspeed=7

# Meteor
mw=40
mh=40
mx=random.randint(0,W-mw)
my=-60
mspeed=5

score=0
game_over=False
running=True

while running:
    clock.tick(60)
    screen.fill(BLACK)

    # Stars
    for i in range(30):
        sx=random.randint(0,W-1)
        sy=random.randint(0,H-1)
        screen.set_at((sx,sy),WHITE)

    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            running=False

        if game_over and e.type==pygame.KEYDOWN:
            if e.key==pygame.K_r:
                px=W//2
                py=H-80

                mx=random.randint(0,W-mw)
                my=-60

                score=0
                mspeed=5
                game_over=False

    keys=pygame.key.get_pressed()

    if not game_over:
        if keys[pygame.K_LEFT] and px>0:
            px-=pspeed

        if keys[pygame.K_RIGHT] and px<W-pw:
            px+=pspeed

        # Meteor movement
        my+=mspeed

        if my>H:
            my=-60
            mx=random.randint(0,W-mw)
            score+=1
            mspeed+=0.4

        # Collision Detection
        if (px<mx+mw and px+pw>mx and py<my+mh and py+ph>my):
            game_over = True

    # Draw Player
    pygame.draw.rect(screen,GREEN,(px,py,pw,ph))

    # Draw Meteor
    pygame.draw.circle(screen,RED,(mx+20,my+20),20)

    # Score
    score_text = font.render(f"Score:{score}",True,WHITE)
    screen.blit(score_text,(10,10))

    if game_over:
        t1 = font.render("GAME OVER",True,WHITE)
        t2 = font.render("Press R to Restart",True,WHITE)

        screen.blit(t1,(150,300))
        screen.blit(t2,(110,340))

    pygame.display.update()

pygame.quit()
