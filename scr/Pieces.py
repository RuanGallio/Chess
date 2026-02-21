import pygame
from itertools import permutations

"""
# TODOs 
[ ] - Add En passant movement
[ ] - Add Castling movements
[ ] - Check if King is Check and prohibit all non-legal movements
[ ] - Flip the board for the black player  
"""


class Piece:
    def __init__(self):
        self.name = ""
        self.color = ""
        self.pos = (0, 0)
        self.has_moved = False
        self.board = None
        self.image = None
        self.image_rect = pygame.Rect(0, 0, 0, 0)

    def __get_ray_moves__(self, directions):
        avaiable_moves = {"empty": [], "capture": []}

        for dx, dy in directions:
            j = 0
            direction_active = True
            while direction_active:
                j += 1
                new_pos = (
                    self.pos[0] + j * dx,
                    self.pos[1] + j * dy,
                )

                if any([x >= 8 or x < 0 for x in new_pos]):
                    direction_active = False
                    break
                if self.board.check_space_empty(new_pos):
                    avaiable_moves["empty"].append(new_pos)
                elif self.board.check_enemy_piece(new_pos):
                    avaiable_moves["capture"].append(new_pos)
                    direction_active = False
                    break
                else:
                    direction_active = False
                    break
        return avaiable_moves

    def __get_avaiable_moves_complete__(self):
        """List all legal moves and flag if its to an empty space or a capturing move"""
        pass

    def draw(self, screen):
        if self.image is not None:
            screen.blit(self.image, self.image_rect)

    def get_avaiable_moves(self):
        """List all legal moves"""
        all_moves = self.__get_avaiable_moves_complete__()

        flat_all_moves = [item for sublist in all_moves.values() for item in sublist]
        return flat_all_moves

    def show_avaiable_moves(self, screen):
        avaiable_moves = self.__get_avaiable_moves_complete__()
        for i in avaiable_moves["empty"]:
            game_square = self.board.get_square_from_pos(i)
            pygame.draw.circle(screen, "green", game_square.rect.center, 30)

        for j in avaiable_moves["capture"]:
            game_square = self.board.get_square_from_pos(j)
            pygame.draw.circle(screen, "red", game_square.rect.center, 30)


class Rook(Piece):
    def __get_avaiable_moves_complete__(self):
        directions = (
            (0, 1),
            (0, -1),
            (-1, 0),
            (1, 0),
        )

        return self.__get_ray_moves__(directions)


class Bishop(Piece):
    def __get_avaiable_moves_complete__(self):
        directions = (
            (1, 1),
            (1, -1),
            (-1, 1),
            (-1, -1),
        )

        return self.__get_ray_moves__(directions)


class Queen(Piece):
    def __get_avaiable_moves_complete__(self):
        directions = list(permutations([0, 1, -1], 2))
        directions.extend([(1, 1), (-1, -1)])
        return self.__get_ray_moves__(directions)


class Knight(Piece):
    def __get_avaiable_moves_complete__(self):
        avaiable_moves = {"empty": [], "capture": []}
        directions = [
            (1, 2),
            (1, -2),
            (2, 1),
            (2, -1),
            (-1, 2),
            (-1, -2),
            (-2, 1),
            (-2, -1),
        ]

        for i in directions:
            new_pos = (self.pos[0] + i[0], self.pos[1] + i[1])
            if any([x >= 8 or x < 0 for x in new_pos]):
                continue
            if self.board.check_space_empty(new_pos):
                avaiable_moves["empty"].append(new_pos)
            elif self.board.check_enemy_piece(new_pos):
                avaiable_moves["capture"].append(new_pos)
                continue
            else:
                continue
        return avaiable_moves


class King(Piece):
    def __get_avaiable_moves_complete__(self):
        directions = list(permutations([0, 1, -1], 2))
        directions.extend([(1, 1), (-1, -1)])
        avaiable_moves = {"empty": [], "capture": []}

        for i in directions:
            new_pos = (self.pos[0] + i[0], self.pos[1] + i[1])
            if any([x >= 8 or x < 0 for x in new_pos]):
                continue
            if self.board.check_space_empty(new_pos):
                avaiable_moves["empty"].append(new_pos)
            elif self.board.check_enemy_piece(new_pos):
                avaiable_moves["capture"].append(new_pos)
                continue
            else:
                continue
        return avaiable_moves


class Pawn(Piece):
    en_passant = False

    def __get_avaiable_moves_complete__(self):
        orientation = -1 if self.color == "w" else 1

        avaiable_moves = {"empty": [], "capture": []}
        new_pos = (self.pos[0], self.pos[1] + 1 * orientation)

        if self.board.check_space_empty(new_pos):
            avaiable_moves["empty"].append((self.pos[0], self.pos[1] + 1 * orientation))
        if not self.has_moved:
            avaiable_moves["empty"].append((self.pos[0], self.pos[1] + 2 * orientation))

        # Check Capture
        for i in [-1, 1]:
            new_pos = (self.pos[0] + i, self.pos[1] + 1 * orientation)
            if any([x >= 8 or x < 0 for x in new_pos]):
                continue
            if self.board.check_enemy_piece(new_pos):
                avaiable_moves["capture"].append(new_pos)

        return avaiable_moves
