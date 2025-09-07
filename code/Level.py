import sys
import random


import pygame
from pygame import Surface, Rect

from pygame.font import Font

from code.Constantes import C_WHITE, WIN_HEIGHT, EVENT_PUPPY
from code.EntityFactory import EntityFactory
from code.Entity import Entity
from code.Player import Player
from code.Puppy import Puppy


class Level:
    def __init__(self, window, name, game_mode):
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity('Level1Bg'))
        self.entity_list.append(EntityFactory.get_entity('Player'))
        self.timeout = 20000
        self.score = 0
        pygame.time.set_timer(EVENT_PUPPY, 1000)

    def run(self):
        pygame.mixer_music.load('asset/LevelMusic.wav')
        pygame.mixer_music.play(-1)
        clock = pygame.time.Clock()

        player = next((ent for ent in self.entity_list if isinstance(ent, Player)), None)

        while True:
            clock.tick(60)
            puppies_to_remove = []

            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.move()

                # Se for um filhote, verifique a colisão com o jogador
                if isinstance(ent, Puppy) and player and player.rect.colliderect(ent.rect):
                    self.score += 1
                    puppies_to_remove.append(ent)

                # Remove os filhotes coletados da lista de entidades
            for puppy in puppies_to_remove:
                self.entity_list.remove(puppy)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == EVENT_PUPPY:
                    choice = random.choice(('Puppy1', 'Puppy2', 'Puppy3', 'Puppy4', 'Puppy5'))
                    self.entity_list.append(EntityFactory.get_entity(choice))

            self.level_text(14, f'{self.name} - Timeout: {self.timeout / 1000:.1f}s', C_WHITE, (10, 5))
            self.level_text(14, f'fps: {clock.get_fps():.0f}', C_WHITE, (10, WIN_HEIGHT - 35))
            self.level_text(14, f'entidades: {len(self.entity_list)}', C_WHITE, (10, WIN_HEIGHT - 20))
            self.level_text(14, f'Pontos: {self.score}', C_WHITE, (10, 50))
            pygame.display.flip()
        pass
    def level_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)