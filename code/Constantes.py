import pygame
from pygame.examples.grid import WINDOW_WIDTH, WINDOW_HEIGHT

# C
C_PURPLE = (148, 0, 211)
C_WHITE = (255, 255, 255)
C_YELLOW = (255, 255, 0)

# E
# E
ENTITY_SPEED = {
    'Img1': 0,
    'Img2': 1,
    'Img3': 2,
    'Img4': 3,
    'Img5': 4,
    'Player': 3,
    'Puppy1': 2,
    'Puppy2': 1,
    'Puppy3': 1,
    'Puppy4': 1,
    'Puppy5': 1
}

EVENT_PUPPY = pygame.USEREVENT + 1

# M
MENU_OPTION = ('RESCUE PUPPIES',
               'RESCUE KITTENS',
               'EXIT')

# W
WIN_WIDTH = 794
WIN_HEIGHT = 451