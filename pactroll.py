

import pygame as pg
from pygame.locals import (K_UP, K_DOWN, K_LEFT, K_RIGHT, K_SPACE, K_1, K_2, K_3, K_h)
import math as m
import random as rd


class GameSprite(pg.sprite.Sprite):
    """ Klasse for alle sprites, skal arves fram og brukes som grunnlaget for alle endringer """
    def __init__(self, x, y, bredde, farge, vindu, isSafe=False):
        super().__init__()
        self.bredde = bredde
        self.x = x
        self.y = y
        self.vindu = vindu
        self.farge = farge
        self.rect = pg.Rect(
            x, y, bredde, bredde
        )
        self.isSafe = isSafe

    def tegn(self):
        """Metode for å tegne spriten"""
        pg.draw.rect(self.vindu, self.farge, self.rect)


class Player(GameSprite):
    """ Klasse for bruker """
    def __init__(self, x, y, bredde, farge, vindu):
        """Konstruktør"""
        super().__init__(x, y, bredde, farge, vindu)
        self.poeng = 0
        self.baseFart = 2
        self.xFart = self.baseFart
        self.yFart = 0


    def flytt(self, taster):
        """Metode for å flytte spilleren"""

        self.rect.x += self.xFart
        self.rect.y += self.yFart


        if taster[K_UP]:
            self.yFart = -self.baseFart
            self.xFart = 0
        if taster[K_DOWN]:
            self.yFart = self.baseFart
            self.xFart = 0
        if taster[K_LEFT]:
            self.xFart = -self.baseFart
            self.yFart = 0
        if taster[K_RIGHT]:
            self.xFart = self.baseFart
            self.yFart = 0




# Initialiserer/starter pygame
pg.init()
pg.mouse.set_visible(False)
fortsett = True
clock=pg.time.Clock()

BREDDE = 400
HOYDE = 400
GUL = (255,255,0)
GRONN = (0,255,0)
GRAA = (200, 200, 200)

# Hindringer og spiller

skjerm = pg.display.set_mode([BREDDE, HOYDE])

mat = []
hinders = []

def nyMat():
    xSpawn = rd.randint(0,BREDDE-20)
    ySpawn = rd.randint(0,BREDDE-20)


    gyldigSpawn = False

    if len(mat) == 0:
        gyldigSpawn = True

    while gyldigSpawn == False:
        xSpawn = rd.randint(0,BREDDE-20)
        ySpawn = rd.randint(0,BREDDE-20)

        nyRect = GameSprite(xSpawn, ySpawn, 20, GUL, skjerm)

        for x in mat:
            if not x.rect.colliderect(nyRect.rect):
                gyldigSpawn = True
                break

    mat.append(GameSprite(xSpawn, ySpawn, 20, GUL, skjerm))


textFont = pg.font.SysFont("modernno20", 20)

for i in range(3):
    nyMat()

bruker = Player(BREDDE/2-10, HOYDE//2-10, 20, GRONN, skjerm)
poeng = 0

while fortsett:

    skjerm.fill((0,0,0))
    for event in pg.event.get():
        if event.type == pg.QUIT:
            fortsett = False

    taster = pg.key.get_pressed()


    bruker.flytt(taster)
    bruker.tegn()


    for x in mat:
        x.tegn()

        if x.rect.colliderect(bruker.rect):
            poeng += 5

            hinders.append(GameSprite(x.x, x.y, 20, GRAA, skjerm, True))

            mat.remove(x)
            nyMat()

    for x in hinders:
        x.tegn()

        if x.rect.colliderect(bruker.rect):
            if not x.isSafe:
                bruker.farge = (255,0,0)
                bruker.tegn()
                fortsett = False
        else:
            x.isSafe = False

    poengtekst = textFont.render(f"Poeng: {poeng}", True, (255,255,255))
    poengtekst_rect = poengtekst.get_rect(topleft=(BREDDE*0.75, 30))
    skjerm.blit(poengtekst, poengtekst_rect)

    pg.display.flip()
    clock.tick(60) #FPS
