import sys
import pygame
from code.LevelStats import LevelStats
from code.Const import WIN_WIDTH, WIN_HEIGHT, MENU_OPTION
from code.level import Level
from code.menu import Menu
from code.score import Score

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))

    def run(self):
        while True:
            score = Score(self.window)
            menu = Menu(self.window)
            menu_return = menu.run()
            player_score = [0, 0]
            if menu_return in (MENU_OPTION[0], MENU_OPTION[1], MENU_OPTION[2]):
                competitive = menu_return == MENU_OPTION[2]
                for level_name in ('Level1', 'Level2'):
                    # Recomeça o nível se o jogador selecionar TRY AGAIN.
                    start_score = player_score[:]
                    show_intro = True
                    while True:
                        player_score[:] = start_score
                        level = Level(self.window, level_name, menu_return, player_score)
                        if show_intro:
                            level.intro_level(f'./asset/Intro{level_name}.png')
                        level_return, winner = level.run(player_score)
                        if level_return == 'RETRY':
                            show_intro = False
                            continue
                        break
                    if level_return != 'TIMEOUT':
                        break
                    if level_name == 'Level1':
                        LevelStats(self.window, player_score, './asset/Level1Bg0.png',
                                   competitive=competitive, winner=winner).run()
                    else:
                        if competitive:
                            score.save(menu_return, player_score, winner)
                        else:
                            score.save(menu_return, player_score)
            elif menu_return == MENU_OPTION[3]:
                score.show()
            elif menu_return == MENU_OPTION[4]:
                pygame.quit()
                sys.exit()
