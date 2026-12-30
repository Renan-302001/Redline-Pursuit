import random
from code.Const import MENU_OPTION, WIN_WIDTH, WIN_HEIGHT
from code.backgorund import Background
from code.player import Player
from code.police import Police

class EntityFactory:
    @staticmethod
    def get_entity(entity_name: str, position=(0, 0), level_name: str = None, game_mode: str = None):
        match entity_name:
            case 'Level1Bg' | 'Level2Bg':
                list_bg = []
                for i in range(7 if entity_name == 'Level1Bg' else 8):
                    list_bg.append(Background(f'{entity_name}{i}', (0, 0)))
                    list_bg.append(Background(f'{entity_name}{i}', (WIN_WIDTH, 0)))
                return list_bg
            case 'Player1':
                return Player('Player1_Chaser' if game_mode == MENU_OPTION[1] else 'Player1', (10, WIN_HEIGHT - 100))
            case 'Player2':
                return Player('Player2_Chaser' if game_mode == MENU_OPTION[1] else 'Player2', (10, WIN_HEIGHT - 205))
            case 'Police':
                if game_mode == MENU_OPTION[1]:
                    police_name = 'Racer1' if level_name == 'Level1' else 'Racer2'
                else:
                    police_name = 'Police1' if level_name == 'Level1' else 'Police2'
                return Police(police_name, (WIN_WIDTH + 10, random.choice([WIN_HEIGHT - 100, WIN_HEIGHT - 205])))
