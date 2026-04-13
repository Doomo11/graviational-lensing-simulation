#importing relevant libraries
import cv2
import numpy as np
import pygame
import pygame_widgets
from pygame_widgets.slider import Slider
from pygame_widgets.textbox import TextBox
from pygame_widgets.button import Button
from pygame_widgets.toggle import Toggle

import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)



#constants to be used in the calculations
ds = 2*(10**22) #m - distance to source
dl = 6*(10**21) #m - distance to black hole
dls = ds - dl #m - distance from black hole to source
g = 6.67430*(10**-11) #gravitational constant
c = 3*(10**8) #m/s - speed of light
m = 2*(10**38) #kg - mass of black hole
theta_e = ((4*g*m*dls)/(c**2*dl*ds))**0.5*(10**6) #rad - Einstein radius
AU = 1.496*10**11 #m - astronomical unit
ly = 9.461*10**15 #m - light year
Mpc = 3.086*10**22 #m - megaparsec
smass = 1.989*10**30 #kg - solar mass
emass = 5.972*10**24 #kg - earth mass

img = cv2.imread(resource_path('stars.jpg'))
img = cv2.resize(img, (800, 800))
img2 = img.copy()
#setting up coordinate grid of pixels
h, w = img.shape[:2]

mid = [h//2, w//2]
X, Y = np.meshgrid(np.arange(w), np.arange(h)) #original coordinates of each pixel

#setting up mouse coordinate variables
mouse_x, mouse_y = w//2, h//2

#black hole starting coordinates
bx = mouse_x
by = mouse_y

#distance of each pixel from the black hole
dx = X - bx
dy = Y - by
beta = (dx**2 + dy**2)**0.5
beta[beta == 0] = 1e-6 #to avoid division by zero

#new coordinates of each pixel after lensing
newX = bx + dx * (beta - theta_e**2) / beta
newY = by + dy * (beta - theta_e**2) / beta

img2 = cv2.remap(img, newX.astype(np.float32), newY.astype(np.float32), interpolation=cv2.INTER_LINEAR)

#converting to pygame usable format

pygame.init()
screen = pygame.display.set_mode((w+350, h))
pygame.display.set_caption('Gravitational Lensing Simulation')

font = pygame.font.Font(resource_path('DejaVuSans.ttf'), 15)
header = pygame.font.Font(resource_path('DejaVuSans.ttf'), 30)

mouse_x, mouse_y = pygame.mouse.get_pos()
cv2.circle(img2, (mouse_x, mouse_y), 15, (0, 0, 0), -1)

bgsurf = pygame.Surface((w, h))

sliderdl = Slider(screen, 875, 80, 200, 10, min=5, max=7, step=0.01, color = (200,200,50))
sliderds = Slider(screen, 875, 160, 200, 10, min=1, max=3, step=0.01, color = (200,200,50))
sliderm = Slider(screen, 875, 240, 200, 10, min=1, max=3, step=0.01, color = (200,200,50))

textunit = header.render('Units', True, (255, 255, 255))
lenunit = font.render('Length:', True, (255, 255, 255))
massunit = font.render('Mass:', True, (255, 255, 255))

lenl = ['m', 'AU', 'ly', 'Mpc']
lenindex = 0
def lenfun():
    global lenindex
    lenindex = (lenindex + 1) % 4

ml = ['kg', 'M\u2609', 'M\u2295']
mindex = 0
def mfun():
    global mindex
    mindex = (mindex + 1) % 3

infodict = {
    'm': """m (meters)
    The standard unit 
    of length""",
    'AU': """AU (astronomical units)
    The average distance 
    from the Earth to the 
    Sun""",
    'ly': """ly (light years)
    The distance light 
    travels in one year""",
    'Mpc': """Mpc (megaparsecs)
    A unit of distance 
    used in astronomy, 
    equal to one million 
    parsecs
    A parsec is the 
    distance at which 
    the parralax angle 
    of a star is one arcsecond
    (1/3600 of a degree).""",
    'kg': """kg (kilograms)
    The standard unit of mass""",
    'M\u2609': """M\u2609 (solar masses)
    How many times the mass 
    of the Sun the black hole is""",
    'M\u2295': """M\u2295 (earth mass)
    How many times the mass 
    of the Earth the black hole is""",
}

textinfo = font.render('', True, (255, 255, 255))

def text(x):
    global textinfo
    textinfo = font.render(x, True, (255, 255, 255))

tog = Toggle(
    screen,
    1050, 310,
    40, 20,
    radius = 2,
    onColor = (50,200,50),
    offColor = (200,50,50),
    handleColor = (255,255,255)
)

screenbg = (90,30,30)

flag = True
while flag:
    events = pygame.event.get()
    pygame_widgets.update(events)
    
    img2 = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
    img2 = cv2.transpose(img2)

    lenbutton = Button(
        screen,
        950, 357,
        70,30,
        text = lenl[lenindex],
        fontSize = 25, font = pygame.font.Font(resource_path('DejaVuSans.ttf'), 25),
        inactiveColour = (200,200,50),
        hoverColour = (250,200,50),
        pressedColour = (250,200,100),
        radius = 2,
        onClick = lambda: lenfun()
    )

    mbutton = Button(
        screen,
        950, 417,
        70,30,
        text = ml[mindex],
        fontSize = 25, font = pygame.font.Font(resource_path('DejaVuSans.ttf'), 25),
        inactiveColour = (200,200,50),
        hoverColour = (250,200,50),
        pressedColour = (250,200,100),
        radius = 2,
        onClick = lambda: mfun()
    )

    leninfo = Button(
        screen,
        1040, 360,
        20,20,
        text = 'i',
        fontSize = 15, font = pygame.font.Font(resource_path('DejaVuSans.ttf'), 15),
        inactiveColour = (200,50,50) if tog.getValue() else screenbg,
        hoverColour = (250,50,50) if tog.getValue() else screenbg,
        textColour = (255,255,255) if tog.getValue() else screenbg,
        radius = 10,
        onClick = lambda: text(infodict[lenl[lenindex]])
    )

    minfo = Button(
        screen,
        1040, 420,
        20,20,
        text = 'i',
        fontSize = 15, font = pygame.font.Font(resource_path('DejaVuSans.ttf'), 15),
        inactiveColour = (200,50,50) if tog.getValue() else screenbg,
        hoverColour = (250,50,50) if tog.getValue() else screenbg,
        textColour = (255,255,255) if tog.getValue() else screenbg,
        radius = 10,
        onClick = lambda: text(infodict[ml[mindex]])
    )

    if lenindex == 0:
        textdl = font.render(f'Distance to black hole: {dl/(10**21):.2f} x 10^21 m', True, (255, 255, 255))
        textds = font.render(f'Distance to source: {ds/(10**22):.2f} x 10^22 m', True, (255, 255, 255))
    elif lenindex == 1:
        textdl = font.render(f'Distance to black hole: {(dl/AU)/(10**10):.2f} AUx10^10', True, (255, 255, 255))
        textds = font.render(f'Distance to source: {(ds/AU)/(10**11):.2f} AUx10^11', True, (255, 255, 255))
    elif lenindex == 2:
        textdl = font.render(f'Distance to black hole: {(dl/ly)/(10**5):.2f} lyx10^5', True, (255, 255, 255))
        textds = font.render(f'Distance to source: {(ds/ly)/(10**6):.2f} lyx10^6', True, (255, 255, 255))
    elif lenindex == 3:
        textdl = font.render(f'Distance to black hole: {(dl/Mpc):.2f} Mpc', True, (255, 255, 255))
        textds = font.render(f'Distance to source: {(ds/Mpc):.2f} Mpc', True, (255, 255, 255))

    if mindex == 0:
        textm = font.render(f'Mass of black hole: {m/(10**38):.2f} x 10^38 kg', True, (255, 255, 255))
    elif mindex == 1:
        textm = font.render(f'Mass of black hole: {(m/smass)/10**8:.2f} M☉x10^8 ', True, (255, 255, 255))
    elif mindex == 2:
        textm = font.render(f'Mass of black hole: {(m/emass)/10**13:.2f} M🜨x10^13 ', True, (255, 255, 255))

    dl = sliderdl.getValue() * (10**21)
    ds = sliderds.getValue() * (10**22)
    dls = ds - dl
    m = sliderm.getValue() * (10**38)
    theta_e = ((4*g*m*dls)/(c**2*dl*ds))**0.5*(10**6)

    pygame.surfarray.blit_array(bgsurf, img2)
    screen.fill(screenbg)
    screen.blit(bgsurf, (0, 0))
    screen.blit(textdl, (819, 50))
    screen.blit(textds, (835, 130))
    screen.blit(textm, (833, 210))
    screen.blit(textunit, (820, 300))
    screen.blit(lenunit, (840, 360))
    screen.blit(massunit, (840, 420))
    if tog.getValue():
        screen.blit(textinfo, (820, 500))
    pygame_widgets.update(events)
    pygame.display.flip()

    mouse_x, mouse_y = pygame.mouse.get_pos()
    if mouse_x > w:
        mouse_x = w//2
        mouse_y = h//2


    #black hole starting coordinates
    bx = mouse_x
    by = mouse_y

    #distance of each pixel from the black hole
    dx = X - bx
    dy = Y - by
    beta = (dx**2 + dy**2)**0.5
    beta[beta == 0] = 1e-6 #to avoid division by zero

    #new coordinates of each pixel after lensing
    newX = bx + dx * (beta - theta_e**2) / beta
    newY = by + dy * (beta - theta_e**2) / beta

    img2 = cv2.remap(img, newX.astype(np.float32), newY.astype(np.float32), interpolation=cv2.INTER_LINEAR)

    cv2.circle(img2, (mouse_x, mouse_y), 15, (0, 0, 0), -1)

    for event in events:
        if event.type == pygame.QUIT:
            flag = False

pygame.quit()
