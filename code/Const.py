import pygame

COLOR_BLUE = (0, 0, 255)
COLOR_BLACK = (0, 0, 0)
C_WHITE = (255, 255, 255)
EVENT_POLICE = pygame.USEREVENT + 1
EVENT_TIMEOUT = pygame.USEREVENT + 2

# Valores reconstruídos a partir das constantes do bytecode Python 3.12.
_bg = [f'Level1Bg{i}' for i in range(7)] + [f'Level2Bg{i}' for i in range(8)]
_names = ['Player1', 'Player1_ChaserTrap', 'Player2', 'Player2_ChaserTrap',
          'Police1', 'Police2', 'Coin', 'Player1_Chaser', 'Player2_Chaser', 'Racer1', 'Racer2']
ENTITY_SPEED = dict(zip(_bg, [2, 4, 8, 12, 16, 20, 20, 2, 4, 8, 12, 16, 18, 20, 20]))
ENTITY_SPEED.update(zip(_names, [3, 8, 3, 8, 5, 5, 3, 3, 3, 5, 5]))
ENTITY_SPAWN = 1500
ENTITY_DAMAGE = dict.fromkeys(_bg, 0)
ENTITY_DAMAGE.update(zip(_names, [1, 60, 1, 60, 15, 15, 0, 5, 5, 15, 15]))
ENTITY_SCORE = dict.fromkeys(_bg, 0)
ENTITY_SCORE.update(zip(_names, [0, 0, 0, 0, 125, 125, 25, 0, 0, 125, 125]))
ENTITY_HEALTH = dict.fromkeys(_bg, 999)
ENTITY_HEALTH.update(zip(_names, [300, 10, 300, 10, 50, 50, 1, 300, 300, 50, 50]))
ENTITY_HEALTH['trap'] = 60
_keys = ('Player1', 'Player2', 'Player1_Chaser', 'Player2_Chaser')
ENTITY_GAS = dict.fromkeys(_keys, 5)
ENTITY_SLOW = dict.fromkeys(_keys, 4)
MENU_OPTION = ('NEW GAME 1P', 'NEW GAME 2P - CHASER', 'NEW GAME 2P - RACER', 'SCORE', 'EXIT')
PLAYER_KEY_UP = dict(zip(_keys, (pygame.K_UP, pygame.K_w, pygame.K_UP, pygame.K_w)))
PLAYER_KEY_DOWN = dict(zip(_keys, (pygame.K_DOWN, pygame.K_s, pygame.K_DOWN, pygame.K_s)))
PLAYER_KEY_LEFT = dict(zip(_keys, (pygame.K_LEFT, pygame.K_a, pygame.K_LEFT, pygame.K_a)))
PLAYER_KEY_RIGHT = dict(zip(_keys, (pygame.K_RIGHT, pygame.K_d, pygame.K_RIGHT, pygame.K_d)))
PLAYER_KEY_TRAP = dict(zip(_keys, (pygame.K_RCTRL, pygame.K_LCTRL, pygame.K_RCTRL, pygame.K_LCTRL)))
TIMEOUT_STEP = 100
TIMEOUT_LEVEL = 10000
WIN_WIDTH = 800
WIN_HEIGHT = 456
SCORE_POS = {'Title': (WIN_WIDTH / 2, 50), 'EnterName': (WIN_WIDTH / 2, 80),
             'Label': (WIN_WIDTH / 2, 90), 'Name': (WIN_WIDTH / 2, 110)}
SCORE_POS.update({i: (WIN_WIDTH / 2, 110 + 20 * i) for i in range(10)})
