
import pygame as pg
from pygame.locals import (K_UP, K_DOWN, K_LEFT, K_RIGHT, K_SPACE, K_1, K_2, K_3, K_h)
import math as m
import random as rd
pg.init()
textFont = pg.font.SysFont("modernno20", 20)



class SpillObjekt(pg.sprite.Sprite):
    """ Klasse for alle sprites, skal arves fram og brukes som grunnlaget for alle endringer """
    def __init__(self, xPosisjon, yPosisjon, bredde, farge, vindu):
        super().__init__()
        self.bredde = bredde
        self.x = xPosisjon
        self.y = yPosisjon
        self.vindu = vindu
        self.farge = farge
        self.rect = pg.Rect(
            xPosisjon, yPosisjon, bredde, bredde
        )

    def tegn(self):
        """Metode for å tegne spriten"""
        pg.draw.rect(self.vindu, self.farge, self.rect)

class Hindring(SpillObjekt):
    pass


class Player(SpillObjekt):
    """ Klasse for bruker """
    def __init__(self, x, y, bredde, vindu):
        """Konstruktør"""
        super().__init__(x, y, bredde, pg.Color('cyan3'), vindu)
        self.poeng = 0
        self.baseFart = 2
        self.baererSau = False
        self.sauBeingHeld = 0

    def flytt(self, taster):
        """Metode for å flytte spilleren"""

        if taster[K_UP]:
            self.rect.y -= self.baseFart
        if taster[K_DOWN]:
            self.rect.y += self.baseFart
        if taster[K_LEFT]:
            self.rect.x -= self.baseFart
        if taster[K_RIGHT]:
            self.rect.x += self.baseFart


        # If moves beyond boundaries

        if self.rect.x <= 0:
            self.rect.x = 0
        elif self.rect.x >= BREDDE - self.bredde:
            self.rect.x = BREDDE - self.bredde

        if self.rect.y <= 0:
            self.rect.y = 0
        elif self.rect.y >= HOYDE - self.bredde:
            self.rect.y = HOYDE - self.bredde

    def reduserFart(self):
        self.baseFart = 1

    def okPoeng(self):
        self.farge = pg.Color('cyan3')
        self.baseFart = 2
        self.baererSau = False
        self.poeng+=5

    def baerSau(self):
        self.baererSau = True
        self.farge = pg.Color('cyan4')
        self.reduserFart()

class Spokelse(SpillObjekt):
    """ Klasse for spøkelse """
    def __init__(self, x, y, bredde, farge, vindu, xFart, yFart):
        """Konstruktør"""
        super().__init__(x, y, bredde, farge, vindu)
        self.xFart = xFart
        self.yFart = yFart


    def flytt(self):
        """Metode for å flytte spilleren"""
        self.rect.x += self.xFart
        self.rect.y += self.yFart

        if self.rect.x <= 100 or self.rect.x >= 500-self.bredde:
            self.xFart*=-1

        if self.rect.y <= 0 or self.rect.y >= 400-self.bredde:
            self.yFart*=-1



def nySau():
    nyX = rd.randint(500, 600-15)
    nyY = rd.randint(0, HOYDE-15)

    nySau = SpillObjekt(nyX, nyY, 15, pg.Color('white'), skjerm)
    sauer.append(nySau)

def nySpokelse():
    nyX = rd.randint(100, 500-20)
    nyY = rd.randint(0, HOYDE-20)


    gyldigFart = False

    while not gyldigFart:
        nyxFart = 2*rd.randint(-1,1)
        nyyFart = 2*rd.randint(-1,2)

        if not (nyxFart == 0 and nyyFart == 0):
            gyldigFart = True
            break

    nySpokelse = Spokelse(nyX, nyY, 20, (255,0,0), skjerm, nyxFart, nyyFart)
    spokelser.append(nySpokelse)

def nyHindring():

    gyldigFart = False

    nyX = rd.randint(100, 500-25)
    nyY = rd.randint(0, HOYDE-25)


    nyHindring = Hindring(nyX, nyY, 25, pg.Color('darkred'),skjerm)
    hindringer.append(nyHindring)



## GAME START VARIABLES


BREDDE = 600
HOYDE = 400
fortsett = True
sauer = []
hindringer = []
spokelser = []

skjerm = pg.display.set_mode([BREDDE, HOYDE])
clock=pg.time.Clock()
bruker = Player(50, HOYDE/2, 20, skjerm)
previousXPos = 0
previousYPos = 0

nySpokelse()

for i in range(3):
    nySau()
    nyHindring()


while fortsett:

    skjerm.fill((0,0,0))

    pg.draw.rect(skjerm, pg.Color('darkolivegreen2'), (100, 0, 400, HOYDE))
    pg.draw.rect(skjerm, pg.Color('darkolivegreen4'), (0, 0, 100, HOYDE))
    pg.draw.rect(skjerm, pg.Color('darkolivegreen4'), (500, 0, 100, HOYDE))

    for event in pg.event.get():
        if event.type == pg.QUIT:
            fortsett = False

    taster = pg.key.get_pressed()

    bruker.tegn()

    kanBrukerBeveg = True

    for x in spokelser:
        x.tegn()
        x.flytt()

        if x.rect.colliderect(bruker.rect):
            skjerm.fill((255,0,0))
            fortsett = False

    for x in sauer:
        x.tegn()

        if x.rect.colliderect(bruker.rect) and not bruker.baererSau:
            bruker.baerSau()
            bruker.baererSau = True
            sauer.remove(x)
        elif x.rect.colliderect(bruker.rect) and bruker.baererSau:
            skjerm.fill((255,0,0))
            print("DEATH")
            fortsett = False


    if bruker.rect.x <= 100 and bruker.baererSau:
        bruker.okPoeng()
        nySau()
        nySpokelse()
        nyHindring()


    for x in hindringer:
        x.tegn()

        if x.rect.colliderect(bruker.rect):
            kanBrukerBeveg = False

            bruker.rect.x = previousXPos
            bruker.rect.y = previousYPos

    previousXPos = bruker.rect.x
    previousYPos = bruker.rect.y

    if kanBrukerBeveg:
        bruker.flytt(taster)

    poengtekst = textFont.render(f"Poeng: {bruker.poeng}", True, (255,255,255))
    poengtekst_rect = poengtekst.get_rect(topleft=(BREDDE*0.75, 30))
    skjerm.blit(poengtekst, poengtekst_rect)

    pg.display.flip()
    clock.tick(60) #FPS
