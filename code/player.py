#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame

from code.Const import ENTITY_SPEED, WIN_HEIGHT, WIN_WIDTH, PLAYER_KEY_UP, PLAYER_KEY_DOWN, PLAYER_KEY_LEFT, \
    PLAYER_KEY_RIGHT, ENTITY_GAS, ENTITY_SLOW, PLAYER_KEY_TRAP
from code.PlayerShot import PlayerShot
from code.entity import Entity


class Player(Entity):
    def __init__(self, name:str, position:tuple):
        super().__init__(name, position)
        self.trap_key_pressed = False

    def move(self, ):
        pressed_key = pygame.key.get_pressed()
        self.rect.centerx -= ENTITY_SLOW[self.name]
        if pressed_key[PLAYER_KEY_UP[self.name]] and self.rect.top > 235:
            self.rect.centery -= ENTITY_SPEED[self.name]
        if pressed_key[PLAYER_KEY_DOWN[self.name]] and self.rect.bottom < WIN_HEIGHT:
            self.rect.centery += ENTITY_SPEED[self.name]
        if pressed_key[PLAYER_KEY_LEFT[self.name]] and self.rect.left > 0:
            self.rect.centerx -= ENTITY_SPEED[self.name]
        if pressed_key[PLAYER_KEY_RIGHT[self.name]] and self.rect.right < WIN_WIDTH:
            self.rect.centerx += ENTITY_GAS[self.name]
        pass

    def trap(self):
        # Armadilhas só existem para os veículos Chaser.
        if self.name not in ('Player1_Chaser', 'Player2_Chaser'):
            return None
        pressed_key = pygame.key.get_pressed()
        if not hasattr(self, 'trap_key_pressed'):
            self.trap_key_pressed = False
        if pressed_key[PLAYER_KEY_TRAP[self.name]]:
            if not self.trap_key_pressed:
                self.trap_key_pressed = True
                return PlayerShot(name=f'{self.name}Trap', position=(self.rect.centerx, self.rect.centery - 35))
        else:
            self.trap_key_pressed = False
