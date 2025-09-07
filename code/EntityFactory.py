import random

from code.Background import Background
from code.Constantes import WIN_WIDTH, WIN_HEIGHT
from code.Player import Player
from code.Puppy import Puppy


class EntityFactory:


    def get_entity(entity_name: str, position=(0, 0)):
        match entity_name:
            case 'Level1Bg':
                list_bg = []
                for i in range(4):
                    list_bg.append(Background(f'Img{i+1}', (0, 0)))
                    list_bg.append(Background(f'Img{i+1}', (WIN_WIDTH, 0)))
                return list_bg
            case 'Player':
                return Player('Player', (10, WIN_HEIGHT - 100))
            case 'Puppy1' | 'Puppy2' | 'Puppy3' | 'Puppy4' | 'Puppy5':
                return Puppy(entity_name, (WIN_WIDTH + 10, random.randint(281, WIN_HEIGHT - 30)))
        return None

