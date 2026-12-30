import sys
import pygame
from pygame.font import Font
from code.Const import COLOR_BLUE, WIN_WIDTH, WIN_HEIGHT

class GameOver:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./asset/Level1Bg0.png').convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)
        self.options = ['TRY AGAIN', 'BACK TO MENU']
        self.selected = 0

    def show(self):
        pygame.mixer_music.load('./asset/Menu.wav')
        pygame.mixer_music.play(-1)
        clock = pygame.time.Clock()
        while True:
            clock.tick(60)
            self.window.blit(self.surf, self.rect)
            self._draw_text(48, 'GAME OVER', COLOR_BLUE, (WIN_WIDTH // 2, WIN_HEIGHT // 2 - 100))
            for i, option in enumerate(self.options):
                color = COLOR_BLUE if i == self.selected else (0, 0, 0)
                self._draw_text(32, option, color, (WIN_WIDTH // 2, WIN_HEIGHT // 2 + i * 50))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        self.selected = (self.selected + 1) % len(self.options)
                    if event.key == pygame.K_UP:
                        self.selected = (self.selected - 1) % len(self.options)
                    if event.key == pygame.K_RETURN:
                        return 'RETRY' if self.selected == 0 else 'MENU'

    def _draw_text(self, size, text, color, center):
        font = Font(None, size)
        text_surf = font.render(text, True, color)
        text_rect = text_surf.get_rect(center=center)
        self.window.blit(text_surf, text_rect)
