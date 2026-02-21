import pygame


class Square:
    def __init__(self):
        self.piece = None
        self.pos = (0, 0)
        self.color = (0, 0, 0)
        self.has_piece = False
        self.rect = pygame.Rect(0, 0, 0, 0)

    def draw(self, screen, square_side_length):
        row = self.pos[0]
        col = self.pos[1]

        x = row * square_side_length
        y = col * square_side_length
        self.rect = pygame.Rect(x, y, square_side_length, square_side_length)

        pygame.draw.rect(
            screen,
            self.color,
            self.rect,
        )
        if self.has_piece and self.piece is not None:
            self.piece.draw(screen)
