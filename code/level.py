import random
import sys
import pygame
from code.Coin import Coin
from code.GameOver import GameOver
from code.Const import (COLOR_BLUE, WIN_HEIGHT, MENU_OPTION, EVENT_POLICE, C_WHITE,
                        EVENT_TIMEOUT, TIMEOUT_STEP, WIN_WIDTH, ENTITY_SPAWN)
from code.EntityMediator import EntityMediator
from code.enitity_Factory import EntityFactory
from code.entity import Entity
from code.player import Player

class Level:
    def __init__(self, window, name: str, game_mode: str, player_score: list[int]):
        self.timeout = 30000
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity(self.name + 'Bg', game_mode=self.game_mode))
        player1 = EntityFactory.get_entity('Player1', game_mode=self.game_mode)
        player1.score = player_score[0]
        self.entity_list.append(player1)
        if self.game_mode in (MENU_OPTION[1], MENU_OPTION[2]):
            player2 = EntityFactory.get_entity('Player2', game_mode=self.game_mode)
            player2.score = player_score[1]
            self.entity_list.append(player2)

    def run(self, player_score: list[int]):
        # Inicia o relógio do nível após o jogador confirmar a introdução.
        pygame.event.clear([EVENT_POLICE, EVENT_TIMEOUT])
        pygame.time.set_timer(EVENT_POLICE, ENTITY_SPAWN)
        pygame.time.set_timer(EVENT_TIMEOUT, TIMEOUT_STEP)
        clock = pygame.time.Clock()
        try:
            return self._play(clock, player_score)
        finally:
            pygame.time.set_timer(EVENT_POLICE, 0)
            pygame.time.set_timer(EVENT_TIMEOUT, 0)

    def _play(self, clock, player_score):
        while True:
            clock.tick(60)
            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.move()
                if isinstance(ent, Player):
                    trap = ent.trap()
                    if trap is not None:
                        self.entity_list.append(trap)
                if ent.name in ('Player1', 'Player1_Chaser'):
                    self.level_text(14, f'Player1 - Health: {ent.health} | Score: {ent.score}', C_WHITE, (10, 25))
                if ent.name in ('Player2', 'Player2_Chaser'):
                    self.level_text(14, f'Player2 - Health: {ent.health} | Score: {ent.score}', C_WHITE, (10, 45))
            if random.randint(0, 1000) < 10:
                y = random.randint(WIN_HEIGHT - 250, WIN_HEIGHT - 100)
                self.entity_list.append(Coin('Coin', (WIN_WIDTH + 10, y)))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == EVENT_POLICE:
                    self.entity_list.append(EntityFactory.get_entity('Police', level_name=self.name, game_mode=self.game_mode))
                if event.type == EVENT_TIMEOUT:
                    self.timeout -= TIMEOUT_STEP
                    if self.timeout <= 0:
                        player1_x = 0
                        player2_x = 0
                        for ent in self.entity_list:
                            if isinstance(ent, Player):
                                if ent.name in ('Player1', 'Player1_Chaser'):
                                    player1_x = ent.rect.centerx
                                    player_score[0] = ent.score
                                if ent.name in ('Player2', 'Player2_Chaser'):
                                    player2_x = ent.rect.centerx
                                    player_score[1] = ent.score
                        if player1_x > player2_x:
                            winner = 'Player1' if self.game_mode == MENU_OPTION[2] else 'Player1_Chaser'
                        elif player2_x > player1_x:
                            winner = 'Player2' if self.game_mode == MENU_OPTION[2] else 'Player2_Chaser'
                        else:
                            winner = 'Tie'
                        return 'TIMEOUT', winner if self.game_mode == MENU_OPTION[2] else None
            if not any(isinstance(ent, Player) for ent in self.entity_list):
                result = GameOver(self.window).show()
                return ('RETRY', None) if result == 'RETRY' else ('MENU', None)
            self.level_text(14, f'{self.name} - Timeout: {self.timeout / 1000: .1f}s', COLOR_BLUE, (10, 5))
            self.level_text(14, f'fps: {clock.get_fps(): .0f}', COLOR_BLUE, (10, WIN_HEIGHT - 35))
            pygame.display.flip()
            EntityMediator.verify_collision(entity_list=self.entity_list)
            EntityMediator.verify_health(entity_list=self.entity_list)

    def intro_level(self, image_path):
        intro_img = pygame.image.load(image_path).convert_alpha()
        intro_rect = intro_img.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2))
        waiting = True
        clock = pygame.time.Clock()
        while waiting:
            clock.tick(60)
            self.window.blit(intro_img, intro_rect)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    waiting = False

    def level_text(self, text_size: int, text: str, text_color: tuple, text_position: tuple):
        text_font = pygame.font.SysFont(name='stencil', size=text_size)
        text_surf = text_font.render(text, True, text_color).convert_alpha()
        text_rect = text_surf.get_rect(left=text_position[0], top=text_position[1])
        self.window.blit(source=text_surf, dest=text_rect)
