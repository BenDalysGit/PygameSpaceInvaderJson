#https://www.youtube.com/watch?v=5-WGGYLT8E8
#https://www.youtube.com/watch?v=9N6a-VLBa2I
#https://thepythoncode.com/article/make-a-button-using-pygame-in-python
import random
import pygame
import Scoreboard

#Set game window variables
pygame.init()
window = pygame.display.set_mode((800, 680))
pygame.display.set_caption("Main Window")

#Verables
dead = False
score = 0
X = 200
fired = False
bullets = []
enemies = []

#Score label variables
font = pygame.font.Font('freesansbold.ttf', 32)
text_surface = font.render('Score: '+str(score), True,(255, 255, 255) ,(0, 0, 0) )
text_rect = text_surface.get_rect(center=(80 , 30))
window.blit(text_surface, text_rect)

#bullets shot from the tank
class Bullet:
    def __init__(self, x):
        self.tankX = x
        self.bulletY = 540

    def ShotBullet(self):
        if (self.bulletY > -10):
            self.bulletY-=10
        pygame.draw.rect(window, (255, 100, 100), (self.tankX, self.bulletY, 10, 10))
        pass

#These are the enimes that fall from the sky
class Enemie:
    def __init__(self):
        self.Y = -50
        self.X = random.randint(10, 730)
        self.bullets = []

    def fly(self):
        self.Y += 10
        pygame.draw.rect(window, (100, 255, 100), (self.X, self.Y, 60, 60))
        pygame.draw.rect(window, (0, 0, 0), (self.X+15, self.Y+10, 10, 10))
        pygame.draw.rect(window, (0, 0, 0), (self.X+35, self.Y+10, 10, 10))
        pygame.draw.rect(window, (0, 0, 0), (self.X, self.Y, 10, 50))
        pygame.draw.rect(window, (0, 0, 0), (self.X+50, self.Y, 10, 50))
        pass
#makes sure that the user cant constantly fire
turn = 0
shoot = True
#Main loop
while True:
    #Run until the player losses
    if dead == False:
        pygame.time.delay(100)
        turn+=1
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        #determains when the user can fire again
        if(turn%15==0):
            enemies.append(Enemie())
            turn = 0
            shoot=True

        #Proccesses user input
        keys = pygame.key.get_pressed()

        #Allows the user to move back & forth
        if keys[pygame.K_LEFT] and X >= 0:
            X -= 20
        if keys[pygame.K_RIGHT] and X <= 700:
            X += 20

        #allows the user to fire
        if keys[pygame.K_SPACE] and shoot:
            bullets.append(Bullet(X+35))
            shoot = False

        #redraws the background
        window.fill((0, 0, 0))

        #Draws the bullets
        for bullet in range(len(bullets)):
            bullets[bullet].ShotBullet()

        #Draws the enemies
        for ene in range(len(enemies)):
            enemies[ene].fly()

        #Detects collisions
        for bullet in bullets:
            for en in enemies:
                if (bullet.tankX > en.X and bullet.tankX < en.X + 60 and bullet.bulletY > en.Y and bullet.bulletY < en.Y + 60):
                    score+=1
                    bullets.remove(bullet)
                    enemies.remove(en)

        #Checks for the users death
        for en in enemies:
            if (en.Y >= 520):
                dead = True

        #Draws the score label
        text_surface = font.render('Score: ' + str(score), True, (255, 255, 255), (0, 0, 0))
        window.blit(text_surface, text_rect)

        #Draws the user
        pygame.draw.rect(window, (255, 255, 255), (X, 540, 80, 20))
        pygame.draw.rect(window, (255, 255, 255), (X+15, 530, 50, 20))
        pygame.draw.rect(window, (255, 255, 255), (X+35, 500, 10, 30))

        #Draws the street
        pygame.draw.rect(window, (255, 255, 255), (0, 570, 800, 20))
        pygame.draw.rect(window, (255, 255, 255), (15, 630, 160, 20))
        pygame.draw.rect(window, (255, 255, 255), (215, 630, 160, 20))
        pygame.draw.rect(window, (255, 255, 255), (415, 630, 160, 20))
        pygame.draw.rect(window, (255, 255, 255), (615, 630, 160, 20))

    else:
        #Scoreboard shown on death & the program ends after the score is saved
        Scoreboard.Score = score
        Scoreboard.drawMenu(window, pygame.event.get())

    pygame.display.flip()
    pygame.display.update()