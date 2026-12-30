import pygame
from pygame.font import Font
from code.Const import C_WHITE, WIN_WIDTH, WIN_HEIGHT

class LevelStats:
    def __init__(self, window, player_score: list[int], bg_image_path: str, winner=None, competitive=False):
        self.window = window
        self.player_score = player_score
        self.font = pygame.font.SysFont('stencil', 20)
        self.next_level_rect = pygame.Rect(10, WIN_HEIGHT - 40, 200, 30)
        self.winner = winner
        self.competitive = competitive
        self.background = pygame.image.load(bg_image_path).convert_alpha()
        self.background = pygame.transform.scale(self.background, (WIN_WIDTH, WIN_HEIGHT))

    def run(self):
        clock = pygame.time.Clock()
        while True:
            clock.tick(60)
            self.window.blit(self.background, (0, 0))
            for i, score in enumerate(self.player_score):
                text_surf = self.font.render(f'Player {i + 1} Score: {score}', True, C_WHITE)
                self.window.blit(text_surf, (WIN_WIDTH // 2 - 50, 100 + i * 30))
            next_text = self.font.render('PRESS ENTER', True, C_WHITE)
            self.window.blit(next_text, (self.next_level_rect.x + 600, self.next_level_rect.y + 5))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    return

    def draw_text(self, text, size, color, center_pos):
        font = Font(None, size)
        surf = font.render(text, True, color).convert_alpha()
        rect = surf.get_rect(center=center_pos)
        self.window.blit(surf, rect)
