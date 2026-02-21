import pygame
from scr.Board import Board

SCREEN_SIZE = (720, 720)
FPS = 60


def main():
    pygame.init()
    pygame.display.set_caption("Chess")
    screen = pygame.display.set_mode(SCREEN_SIZE)
    clock = pygame.time.Clock()
    board = Board()

    try:
        while board.running:
            for event in pygame.event.get():
                board.handle_event(event, screen)

            if board.initial_load:
                board.draw_board(screen)
            pygame.display.flip()
            clock.tick(FPS)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
