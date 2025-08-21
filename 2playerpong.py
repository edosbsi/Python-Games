
import pygame as pg
from pygame.locals import (K_UP, K_DOWN, K_w, K_s, K_e)
import math as m
import random as rd
pg.init()
textFont = pg.font.SysFont("modernno20", 20)
pg.mouse.set_visible(False)

class SpillObjekt(pg.sprite.Sprite): #
    """ Klasse for alle sprites, skal arves fram og brukes som grunnlaget for alle endringer """
    def __init__(self, xPosisjon, yPosisjon, bredde, hoyde, farge, baseFart, vindu):
        super().__init__()
        self.bredde = bredde
        self.hoyde = hoyde
        self.x = xPosisjon
        self.y = yPosisjon
        self.vindu = vindu
        self.farge = farge
        self.xBaseFart = baseFart
        self.yBaseFart = baseFart
        self.rect = pg.Rect(
            xPosisjon, yPosisjon, bredde, hoyde
        )

    def tegn(self):
        """Metode for å tegne spriten"""
        pg.draw.rect(self.vindu, self.farge, self.rect)


class Player(SpillObjekt):
    """ Klasse for bruker """
    brukerId = 1

    def __init__(self, x, y, vindu):
        """Konstruktør"""
        super().__init__(x, y, 5, 30, (255,255,255), 2, skjerm)
        self.poeng = 0
        self.unikId = Player.brukerId
        Player.brukerId+=1

    def flytt(self, taster):
        """Metode for å flytte spilleren"""

        if self.unikId == 1:
            if taster[K_w]:
                self.rect.y -= self.yBaseFart
            if taster[K_s]:
                self.rect.y += self.yBaseFart

        if self.unikId == 2:
            if taster[K_UP]:
                self.rect.y -= self.yBaseFart
            if taster[K_DOWN]:
                self.rect.y += self.yBaseFart

        # Unngår at brukeren beveger seg utenfor
        if self.rect.y <= 0:
            self.rect.y = 0
        elif self.rect.y >= HOYDE - self.bredde:
            self.rect.y = HOYDE - self.bredde


class Ball(SpillObjekt):
    """ Klasse for ballen """

    def flytt(self):
        """Metode for å flytte spilleren"""

        self.rect.x += self.xBaseFart
        self.rect.y += self.yBaseFart

        # Left wall
        if self.rect.x <= 0:
            player2.poeng+=1
            self.xBaseFart *= -1

        # Right wall
        if self.rect.x+self.bredde >= BREDDE:
            player1.poeng+=1
            self.xBaseFart *= -1

        # Up wall
        if self.rect.y <= 0:
            self.yBaseFart *= -1

        # Down wall
        if self.rect.y + self.bredde >= HOYDE:
            self.yBaseFart *=-1


    def tegn(self):
        """Metode for å tegne spriten"""
        pg.draw.circle(self.vindu, self.farge, (self.rect.x+(self.bredde/2), self.rect.y+(self.bredde/2)), self.bredde)

## SPILL-START


BREDDE = 400
HOYDE = 200
fortsett = True


skjerm = pg.display.set_mode([BREDDE, HOYDE])

clock=pg.time.Clock()


ballen = Ball(BREDDE/2, HOYDE/2, 8, 8, (255,255,255), 2, skjerm)
player1 = Player(0, (HOYDE//2-30/2), skjerm)
player2 = Player(BREDDE-5, (HOYDE//2-30/2), skjerm)


spillere = [player1, player2]

while fortsett:

    for event in pg.event.get():
        if event.type == pg.QUIT:
            fortsett = False

            if event.key == pg.K_e:
                pg.quit()
                sys.exit()


    taster = pg.key.get_pressed()

    skjerm.fill((0,0,0))

    for x in spillere:
        x.tegn()
        x.flytt(taster)

        if ballen.rect.colliderect(x.rect):
            ballen.xBaseFart *= -1
            ballen.yBaseFart *= -1

    ballen.tegn()
    ballen.flytt()

    poengplayer1 = textFont.render(f"{player1.poeng}", True, (255,255,255))
    poengplayer1_rect = poengplayer1.get_rect(topleft=(10, 10))
    skjerm.blit(poengplayer1, poengplayer1_rect)

    poengplayer2 = textFont.render(f"{player2.poeng}", True, (255,255,255))
    poengplayer2_rect = poengplayer2.get_rect(topright=(BREDDE-10, 10))
    skjerm.blit(poengplayer2, poengplayer2_rect)

    pg.display.flip()
    clock.tick(60) #FPS
