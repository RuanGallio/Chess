import pygame
from scr.Pieces import Pawn, Rook, Bishop, King, Knight, Queen
from scr.Square import Square


class Board:
    PIECES_MAP = {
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

    PIECES_TYPE = {
        "pawn": Pawn,
        "rook": Rook,
        "bishop": Bishop,
        "knight": Knight,
        "queen": Queen,
        "king": King,
    }

    def __init__(self):
        self.squares = {}
        self.selected_piece = None
        self.has_selected_piece = False
        self.initial_load = True
        self.running = True
        self.round = 0
        self.square_side_length = 90

    def get_piece_type(self, name: str):
        name = name.removeprefix("w_").removeprefix("b_")
        return self.PIECES_TYPE[name]

    def draw_board(self, screen):
        if self.initial_load:
            self.initial_load = False
            for row in range(8):
                for col in range(8):
                    x = row * self.square_side_length
                    y = col * self.square_side_length
                    color = (251, 194, 115) if (row + col) % 2 == 0 else (149, 83, 59)
                    rect = pygame.Rect(
                        y, x, self.square_side_length, self.square_side_length
                    )

                    square = Square()
                    square.color = color
                    square.pos = (col, row)
                    square.rect = rect

                    if square.pos in self.PIECES_MAP:
                        # TODO: REFACTOR THIS SHIT
                        piece_class = self.get_piece_type(self.PIECES_MAP[square.pos])
                        piece = piece_class()
                        piece.pos = square.pos
                        piece.board = self
                        piece.name = self.PIECES_MAP[square.pos]

                        piece.color = piece.name[0]
                        piece.image = pygame.image.load(f"./Pieces/{piece.name}.svg")
                        piece.image_rect = piece.image.get_rect()
                        piece.image_rect.center = square.rect.center

                        square.piece = piece
                        square.has_piece = True

                    self.squares[square.pos] = square

        for sq in self.squares:
            self.squares[sq].draw(screen, self.square_side_length)

    def get_square_from_mouse_position(self, square_side_length):
        return (
            pygame.mouse.get_pos()[0] // square_side_length,
            pygame.mouse.get_pos()[1] // square_side_length,
        )

    def handle_event(self, event, screen):
        if event.type == pygame.QUIT:
            self.running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.handle_turn(screen)

    def handle_select_piece(self, screen, selected_square, player):
        board_sq = self.squares[selected_square]
        if board_sq.has_piece:
            sq_piece = board_sq.piece
            if sq_piece.color != player:
                return
            self.selected_piece = sq_piece
            self.has_selected_piece = True

            sq_piece.show_avaiable_moves(screen)
            return
        else:
            return

    def handle_move(self, screen, selected_square):
        board_sq = self.squares[selected_square]
        if not board_sq.has_piece or board_sq.piece.color != self.selected_piece.color:
            avaiable_moves = self.selected_piece.get_avaiable_moves()
            if selected_square in avaiable_moves:

                board_sq.piece = self.selected_piece
                board_sq.has_piece = True
                self.squares[self.selected_piece.pos].has_piece = (
                    False  # Changes old square to "DOES NOT HAVE PIECE"
                )

                self.selected_piece.has_moved = True
                self.selected_piece.pos = selected_square
                self.selected_piece.image_rect.center = board_sq.rect.center

                self.has_selected_piece = False
                self.round += 1
            else:
                self.has_selected_piece = False
        else:
            self.has_selected_piece = False

        self.draw_board(screen)

    def handle_turn(self, screen):
        round = self.round
        color_allowed = "w" if round % 2 == 0 else "b"
        selected_square = self.get_square_from_mouse_position(self.square_side_length)

        # Select piece to move
        if not self.has_selected_piece:
            self.handle_select_piece(screen, selected_square, color_allowed)

        # Move selected piece
        else:
            self.handle_move(screen, selected_square)
        return

    def check_space_empty(self, pos):
        return not self.squares[pos].has_piece

    def check_enemy_piece(self, pos):
        square = self.squares[pos]
        return square.has_piece and square.piece.color != self.selected_piece.color

    def get_square_from_pos(self, pos):
        return self.squares[pos]
