import pygame
from pathlib import Path

pygame.init()
screen = pygame.display.set_mode((720, 720))
clock = pygame.time.Clock()
running = True
dt = 0
pos = pygame.Vector2(45, 45)
square_side_lenght = 90
# load pieces images
pasta = Path("./Pieces")


class Piece:
    name = str
    pos = (0, 0)
    image = pygame.image
    image_rect = pygame.Rect
    color = "b" or "w"

    def draw(self):
        screen.blit(self.image, self.image_rect)


class Square:
    piece = Piece
    pos = (int, int)
    color = (0, 0, 0)
    has_piece = False
    rect = pygame.Rect

    def draw(self):
        row = self.pos[0]
        col = self.pos[1]

        x = row * square_side_lenght
        y = col * square_side_lenght
        self.rect = pygame.Rect(x, y, square_side_lenght, square_side_lenght)

        pygame.draw.rect(
            screen,
            self.color,
            self.rect,
        )
        if self.has_piece:
            self.piece.draw()


class Board:
    squares = {}
    selected_piece = Piece
    has_selected_piece = False
    initial_load = True
    round = 0
    pieces_map = {
        (0, 0): "b_rook",
        (1, 0): "b_knight",
        (2, 0): "b_bishop",
        (3, 0): "b_queen",
        (4, 0): "b_king",
        (5, 0): "b_bishop",
        (6, 0): "b_knight",
        (7, 0): "b_rook",
        (0, 1): "b_pawn",
        (1, 1): "b_pawn",
        (2, 1): "b_pawn",
        (3, 1): "b_pawn",
        (4, 1): "b_pawn",
        (5, 1): "b_pawn",
        (6, 1): "b_pawn",
        (7, 1): "b_pawn",
        (0, 6): "w_pawn",
        (1, 6): "w_pawn",
        (2, 6): "w_pawn",
        (3, 6): "w_pawn",
        (4, 6): "w_pawn",
        (5, 6): "w_pawn",
        (6, 6): "w_pawn",
        (7, 6): "w_pawn",
        (0, 7): "w_rook",
        (1, 7): "w_knight",
        (2, 7): "w_bishop",
        (3, 7): "w_queen",
        (4, 7): "w_king",
        (5, 7): "w_bishop",
        (6, 7): "w_knight",
        (7, 7): "w_rook",
    }

    def draw_board(self):
        if self.initial_load:
            self.initial_load = False
            for row in range(8):
                for col in range(8):
                    x = row * square_side_lenght
                    y = col * square_side_lenght
                    color = (251, 194, 115) if (row + col) % 2 == 0 else (149, 83, 59)
                    rect = pygame.Rect(y, x, square_side_lenght, square_side_lenght)

                    square = Square()
                    square.color = color
                    square.pos = (col, row)
                    square.rect = rect
                    if square.pos in self.pieces_map:
                        piece = Piece()
                        piece.pos = square.pos
                        piece.name = self.pieces_map[square.pos]
                        piece.color = piece.name[0]
                        piece.image = pygame.image.load(f"./Pieces/{piece.name}.svg")
                        piece.image_rect = piece.image.get_rect()
                        piece.image_rect.center = square.rect.center

                        square.piece = piece
                        square.has_piece = True

                    self.squares[square.pos] = square

        for sq in self.squares:
            self.squares[sq].draw()


def get_square_from_mouse_position():
    return (pygame.mouse.get_pos()[0] // 90, pygame.mouse.get_pos()[1] // 90)


def handle_turn():
    round = board.round
    color_allowed = "w" if round % 2 == 0 else "b"
    print(color_allowed)
    print(round)
    selected_square = get_square_from_mouse_position()
    if not board.has_selected_piece:
        board_sq = board.squares[selected_square]
        if board_sq.has_piece:
            sq_piece = board.squares[selected_square].piece
            print(f"Square has piece {sq_piece.name}")
            if sq_piece.color != color_allowed:
                return
            board.selected_piece = sq_piece
            board.has_selected_piece = True
        else:
            print("Square does not have piece")
            return
    else:
        board_sq = board.squares[selected_square]
        if not board_sq.has_piece or board_sq.piece.color != board.selected_piece.color:
            board_sq.has_piece = True
            board_sq.piece = board.selected_piece
            board.squares[board.selected_piece.pos].has_piece = False

            board.selected_piece.pos = selected_square
            board.selected_piece.image_rect.center = board_sq.rect.center
            board.has_selected_piece = False
            board.round += 1
            board.draw_board()
            return
        else:
            board.has_selected_piece = False
    return


board = Board()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            handle_turn()

    if board.initial_load:
        board.draw_board()
    pygame.display.flip()

pygame.quit()
