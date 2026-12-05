from abc import ABC, abstractmethod

class Piece(ABC):
    def __init__(self, color, position):
        """
        Inicializuje šachovou figurku.
        
        :param color: Barva figurky ('white' nebo 'black').
        :param position: Aktuální pozice na šachovnici jako tuple (row, col).
        """
        self.__color = color
        self.__position = position

    @abstractmethod
    def possible_moves(self):
        """
        Vrací všechny možné pohyby figurky.
        Musí být implementováno v podtřídách.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        pass

    @staticmethod
    def is_position_on_board(position):
        return 1 <= position[0] <= 8 and 1 <= position[1] <= 8

    @staticmethod
    def filter_positions_on_board(positions):
        """
        Ponechá jen pozice, které leží na šachovnici.

        :param positions: Seznam pozic [(row, col), ...].
        :return: Seznam pozic uvnitř šachovnice.
        """
        return [position for position in positions if Piece.is_position_on_board(position)]

    @property
    def color(self):
        return self.__color

    @property
    def position(self):
        return self.__position

    @position.setter
    def position(self, new_postion):
        self.__position = new_postion

    def __str__(self):
        return f'Piece({self.color}) at position {self.position}'


class Pawn(Piece):
    def possible_moves(self):
        """
        Vrací možné tahy pěšce: bílý o jedno pole vpřed (řádek +1),
        černý o jedno pole zpět (řádek -1).

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        if self.color == 'white':
            moves = [(row + 1, col)]
        elif self.color == 'black':
            moves = [(row - 1, col)]
        else:
            moves = []
        return self.filter_positions_on_board(moves)
    
    def __str__(self):
        return f'Pawn({self.color}) at position {self.position}'


class Knight(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy jezdce.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        moves = [
            (row + 2, col + 1), (row + 2, col - 1),
            (row - 2, col + 1), (row - 2, col - 1),
            (row + 1, col + 2), (row + 1, col - 2),
            (row - 1, col + 2), (row - 1, col - 2)
        ]
        # Filtruje tahy, které jsou mimo šachovnici
        final_moves = []
        for move in moves:
            if self.is_position_on_board(move):
                final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Knight({self.color}) at position {self.position}'


class Bishop(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy střelce (po úhlopříčkách).

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        moves = []
        for d_row, d_col in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
            new = (row + d_row, col + d_col)
            while self.is_position_on_board(new):
                moves.append(new)
                new = (new[0] + d_row, new[1] + d_col)
        return moves

    def __str__(self):
        return f'Bishop({self.color}) at position {self.position}'


class Rook(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy věže (po řádcích a sloupcích).

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        moves = []
        for d_row, d_col in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            new = (row + d_row, col + d_col)
            while self.is_position_on_board(new):
                moves.append(new)
                new = (new[0] + d_row, new[1] + d_col)
        return moves

    def __str__(self):
        return f'Rook({self.color}) at position {self.position}'


class Queen(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy dámy (jako věž i střelec dohromady).

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        moves = []
        for d_row, d_col in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]:
            new = (row + d_row, col + d_col)
            while self.is_position_on_board(new):
                moves.append(new)
                new = (new[0] + d_row, new[1] + d_col)
        return moves

    def __str__(self):
        return f'Queen({self.color}) at position {self.position}'


class King(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy krále (o jedno pole všemi směry).

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        moves = []
        for d_row in (-1, 0, 1):
            for d_col in (-1, 0, 1):
                if d_row == 0 and d_col == 0:
                    continue  # zůstat na místě není tah
                move = (row + d_row, col + d_col)
                if self.is_position_on_board(move):
                    moves.append(move)
        return moves

    def __str__(self):
        return f'King({self.color}) at position {self.position}'


if __name__ == "__main__":
    piece = Knight("black", (1, 2))
    print(piece)
    print(piece.possible_moves())
